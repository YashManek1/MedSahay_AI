from app.services.ai_service import AIService
from app.services.firestore_service import FirestoreService
from app.services.maps_service import MapsService
from app.schemas.appointment import AppointmentCreate
from google.adk.tools import FunctionTool
from datetime import datetime
import random

# Initialize services that the tools will use
ai_service = AIService()
firestore_service = FirestoreService()
maps_service = MapsService()


def analyze_patient_symptoms(chat_history: str) -> dict:
    """
    Analyzes a patient's chat history to determine urgency, possible conditions,
    a summary for the doctor, and the next question to ask. Use this tool
    for initial patient triage.
    """
    print(f"TOOL: Analyzing symptoms from chat history...")
    return ai_service.get_triage_analysis(chat_history)


def schedule_appointment_and_update_queue(
    patient_id: str, doctor_id: str, clinic_id: str, appointment_time: str
) -> dict:
    """
    Schedules a new patient appointment, adds them to the dynamic queue,
    and recalculates the queue for the specified doctor based on live travel times.
    """
    print(f"TOOL: Scheduling appointment for patient {patient_id}...")
    appointment_data = AppointmentCreate(
        patient_id=patient_id,
        doctor_id=doctor_id,
        clinic_id=clinic_id,
        appointment_time=datetime.fromisoformat(appointment_time),
    )
    new_appointment = firestore_service.create_appointment_sync(appointment_data)
    # Simulate queue update
    firestore_service.update_appointment_sync(new_appointment.id, {"status": "queued"})
    appointments = firestore_service.get_queued_appointments_for_doctor_sync(doctor_id)
    clinic_location = "Chhatrapati Shivaji Maharaj International Airport"
    etas = {
        appt.id: maps_service.get_travel_time(
            f"{random.uniform(19.0, 19.2)}, {random.uniform(72.8, 73.0)}",
            clinic_location,
        )
        for appt in appointments
    }
    sorted_appointments = sorted(appointments, key=lambda appt: etas.get(appt.id, 999))
    for i, appt in enumerate(sorted_appointments):
        firestore_service.update_appointment_sync(appt.id, {"queue_position": i + 1})
    print(f"TOOL: Queue for doctor {doctor_id} updated.")
    return new_appointment.model_dump(mode="json")


def summarize_consultation_from_transcript(
    consultation_id: str, transcript: str
) -> dict:
    """
    Takes a consultation ID and a full text transcript, generates a structured
    clinical summary, and saves it to the database.
    """
    print(f"TOOL: Summarizing transcript for consultation {consultation_id}...")
    summary = ai_service.get_consultation_summary(transcript)
    firestore_service.update_consultation_sync(
        consultation_id, {"summary": summary, "transcript": transcript}
    )
    return summary


# ---- Wrap functions as ADK tools ----
analyze_patient_symptoms_tool = FunctionTool(func=analyze_patient_symptoms)
schedule_appointment_and_update_queue_tool = FunctionTool(
    func=schedule_appointment_and_update_queue
)
summarize_consultation_from_transcript_tool = FunctionTool(
    func=summarize_consultation_from_transcript
)

# ---- List of tools to register in agent ----
TOOLS = [
    analyze_patient_symptoms_tool,
    schedule_appointment_and_update_queue_tool,
    summarize_consultation_from_transcript_tool,
]
