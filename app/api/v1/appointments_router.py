from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.appointment import AppointmentCreate
from google.adk.runners import InMemoryRunner
from app.dependencies import get_runner

router = APIRouter()


@router.post("/book", status_code=status.HTTP_202_ACCEPTED)
async def book_appointment(
    appointment_data: AppointmentCreate, runner: InMemoryRunner = Depends(get_runner)
):
    try:
        # Create a natural language instruction for the agent
        instruction = (
            f"Schedule a new appointment for patient_id '{appointment_data.patient_id}' "
            f"with doctor_id '{appointment_data.doctor_id}' in clinic_id '{appointment_data.clinic_id}' "
            f"at the time '{appointment_data.appointment_time.isoformat()}'. "
            f"After scheduling, update the doctor's patient queue."
        )

        # Asynchronously execute the agent
        await runner.run(instruction)

        return {
            "status": "processing",
            "message": "Your appointment is being scheduled by the agent.",
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e)
        )
