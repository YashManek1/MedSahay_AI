from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    gcp_project_id: str
    gcp_project_location: str = "us-central1"
    google_api_key: str # ADK uses this name
    google_maps_api_key: str
    twilio_account_sid: str
    twilio_auth_token: str
    twilio_whatsapp_number: str

    class Config:
        env_file = ".env"

settings = Settings()