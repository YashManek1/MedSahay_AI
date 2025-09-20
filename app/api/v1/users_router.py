from fastapi import APIRouter, Depends, Header, HTTPException, status
from app.services.firebase_service import FirebaseService
from app.services.firestore_service import FirestoreService
from app.dependencies import get_firebase_service, get_firestore_service

router = APIRouter()


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(
    authorization: str = Header(...),
    firebase_service: FirebaseService = Depends(get_firebase_service),
    firestore_service: FirestoreService = Depends(get_firestore_service),
):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization scheme.")

    token = authorization.split("Bearer ")[1]
    decoded_token = firebase_service.verify_id_token(token)
    uid = decoded_token.get("uid")
    phone_number = decoded_token.get("phone_number")

    user_record = await firestore_service.get_user(uid)
    if user_record:
        return {"status": "success", "message": "User already registered."}

    await firestore_service.create_user(uid, {"phone_number": phone_number})
    return {"status": "success", "message": "User registered successfully."}
