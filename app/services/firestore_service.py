from google.cloud import firestore
from app.schemas.appointment import AppointmentCreate, Appointment
import asyncio

class FirestoreService:
    def __init__(self):
        # The ADK tools run synchronously, so we need a sync client
        self.sync_db = firestore.Client()
        self.async_db = firestore.AsyncClient()

    # --- Sync Methods (for ADK Tools) ---
    def create_appointment_sync(self, appointment_data: AppointmentCreate) -> Appointment:
        doc_ref = self.sync_db.collection("appointments").add(appointment_data.model_dump(mode='json'))[1]
        return Appointment(id=doc_ref.id, **appointment_data.model_dump())

    def get_queued_appointments_for_doctor_sync(self, doctor_id: str) -> list[Appointment]:
        docs = self.sync_db.collection("appointments").where("doctor_id", "==", doctor_id).where("status", "==", "queued").stream()
        return [Appointment(id=doc.id, **doc.to_dict()) for doc in docs]

    def update_appointment_sync(self, appointment_id: str, data: dict):
        self.sync_db.collection("appointments").document(appointment_id).update(data)

    def update_consultation_sync(self, consultation_id: str, data: dict):
        self.sync_db.collection("consultations").document(consultation_id).update(data)

    # --- Async Methods (for FastAPI Routers if needed) ---
    async def get_user(self, uid: str) -> dict | None:
        doc_ref = self.async_db.collection("users").document(uid)
        doc = await doc_ref.get()
        return doc.to_dict() if doc.exists else None

    async def create_user(self, uid: str, user_data: dict):
        await self.async_db.collection("users").document(uid).set(user_data)