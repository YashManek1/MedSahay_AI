from fastapi import Request
from google.adk.runners import InMemoryRunner
from app.services.firebase_service import FirebaseService
from app.services.firestore_service import FirestoreService


def get_runner(request: Request) -> InMemoryRunner:
    return request.app.state.runner


def get_firebase_service(request: Request) -> FirebaseService:
    return request.app.state.firebase_service


def get_firestore_service(request: Request) -> FirestoreService:
    return request.app.state.firestore_service
