from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class AppointmentCreate(BaseModel):
    patient_id: str
    doctor_id: str
    clinic_id: str
    appointment_time: datetime

class Appointment(AppointmentCreate):
    id: str
    status: str = "pending"
    queue_position: Optional[int] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)