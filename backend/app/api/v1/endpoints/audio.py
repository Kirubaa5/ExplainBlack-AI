from fastapi import APIRouter, File, UploadFile, Form, HTTPException, status
from fastapi.responses import Response
from app.providers.speech import SpeechService
import uuid

router = APIRouter(prefix="/audio", tags=["Audio (STT / TTS)"])
speech_service = SpeechService()

@router.post("/transcriptions")
async def transcribe_audio(
    audio: UploadFile = File(...),
    session_id: str = Form(...)
):
    try:
        audio_bytes = await audio.read()
        if not audio_bytes:
            raise HTTPException(status_code=400, detail="Empty audio recording received")

        result = await speech_service.transcribe(audio_bytes, filename=audio.filename or "audio.webm")
        return {
            "transcription_id": str(uuid.uuid4()),
            "transcript": result["transcript"],
            "duration_seconds": len(audio_bytes) / 16000.0, # approximation
            "provider": "openai",
            "model": result["model"],
            "warnings": [],
            "status": "completed"
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.post("/speech")
async def synthesize_speech(payload: dict):
    text = payload.get("text")
    if not text:
        raise HTTPException(status_code=400, detail="Text is required for speech synthesis")

    try:
        audio_bytes = await speech_service.synthesize(text)
        return Response(content=audio_bytes, media_type="audio/mpeg")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
