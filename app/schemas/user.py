from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    uid: str
    phone_number: str
    fcm_token: Optional[str] = None
    current_location: Optional[str] = None