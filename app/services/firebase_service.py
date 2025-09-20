import firebase_admin
from firebase_admin import credentials, auth, messaging, storage
from app.core.config import settings
from fastapi import HTTPException, status

class FirebaseService:
    def __init__(self):
        if not firebase_admin._apps:
            try:
                cred = credentials.ApplicationDefault()
                firebase_admin.initialize_app(cred, {
                    'storageBucket': f'{settings.gcp_project_id}.appspot.com'
                })
                print("INFO:     Firebase Admin SDK initialized successfully.")
            except Exception as e:
                print(f"CRITICAL: Failed to initialize Firebase Admin SDK: {e}")

    def verify_id_token(self, token: str) -> dict:
        try:
            return auth.verify_id_token(token)
        except auth.ExpiredIdTokenError:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired.")
        except auth.InvalidIdTokenError:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token.")

    def upload_file_to_storage(self, file_path: str, destination_blob_name: str) -> str:
        bucket = storage.bucket()
        blob = bucket.blob(destination_blob_name)
        blob.upload_from_filename(file_path)
        blob.make_public()
        return blob.public_url