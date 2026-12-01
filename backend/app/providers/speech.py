import time
import logging
from openai import AsyncOpenAI
from app.core.config import settings
from app.providers.errors import ProviderError

logger = logging.getLogger(__name__)


class SpeechService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def transcribe(self, audio_file_bytes: bytes, filename: str = "audio.wav") -> dict:
        try:
            import io
            file_obj = io.BytesIO(audio_file_bytes)
            file_obj.name = filename
            transcript = await self.client.audio.transcriptions.create(
                model=settings.openai_stt_model,
                file=file_obj,
            )
            return {"transcript": transcript.text, "model": settings.openai_stt_model}
        except Exception as exc:
            logger.error(f"STT transcription error: {exc}")
            raise ProviderError(str(exc), provider="openai", retryable=True)

    async def synthesize(self, text: str) -> bytes:
        try:
            response = await self.client.audio.speech.create(
                model=settings.openai_tts_model,
                voice="alloy",
                input=text,
            )
            return response.content
        except Exception as exc:
            logger.error(f"TTS synthesis error: {exc}")
            raise ProviderError(str(exc), provider="openai", retryable=True)
