from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, status
from google.adk.runners import InMemoryRunner
from app.dependencies import get_runner
import uuid
import os

router = APIRouter()

TEMP_DIR = "/tmp/medisync_uploads"
os.makedirs(TEMP_DIR, exist_ok=True)

@router.post("/upload/audio", status_code=status.HTTP_202_ACCEPTED)
async def upload_consultation_audio(
    consultation_id: str = Form(...),
    audio_file: UploadFile = File(...),
    runner: InMemoryRunner = Depends(get_runner)
):
    if not audio_file.content_type.startswith("audio/"):
        raise HTTPException(status_code=400, detail="Invalid file type.")

    # In a real app, you'd upload to GCS and use the GCS URI.
    # For now, we'll simulate reading the content as a transcript.
    # This part would require a proper Speech-to-Text service integration.
    transcript = "Simulated transcript: Patient complains of a sore throat. Doctor advises rest and warm liquids."

    try:
        instruction = (
            f"Summarize the transcript for consultation ID '{consultation_id}'. "
            f"Here is the transcript: '{transcript}'"
        )
        await runner.run(instruction)

        return {"status": "processing", "message": "Audio file is being processed for summarization."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")