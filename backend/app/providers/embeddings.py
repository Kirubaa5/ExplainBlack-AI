import time
import logging
from openai import AsyncOpenAI
from app.core.config import settings
from app.providers.errors import ProviderError

logger = logging.getLogger(__name__)


class EmbeddingService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def embed_texts(self, texts: list[str]) -> list[list[float]]:
        try:
            response = await self.client.embeddings.create(
                model=settings.openai_embedding_model,
                input=texts,
            )
            return [item.embedding for item in response.data]
        except Exception as exc:
            logger.error(f"Embedding generation error: {exc}")
            raise ProviderError(str(exc), provider="openai", retryable=True)
