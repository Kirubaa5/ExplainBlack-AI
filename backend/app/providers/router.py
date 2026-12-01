import logging
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import settings
from app.providers.gemini_provider import GeminiProvider
from app.providers.openai_provider import OpenAIProvider
from app.providers.schemas import ProviderRequest, ProviderResponse
from app.providers.retry import retry_with_backoff
from app.providers.circuit_breaker import CircuitBreaker
from app.providers.usage import record_ai_usage
from app.providers.errors import ProviderError

logger = logging.getLogger(__name__)


class ProviderRouter:
    def __init__(self):
        self.gemini = GeminiProvider()
        self.openai = OpenAIProvider()
        self.cb = CircuitBreaker()

    async def execute(self, db: AsyncSession, request: ProviderRequest, user_id: uuid.UUID | None = None) -> ProviderResponse:
        # Routing policy: conceptual & reasoning tasks go to Gemini; speech / verification go to OpenAI
        if request.task_type in {"CONCEPT_ASSESSMENT", "MISCONCEPTION_VERIFICATION", "QUESTION_GENERATION", "PRACTICAL_ASSESSMENT", "FEEDBACK_GENERATION"}:
            primary_provider = self.gemini if settings.primary_llm_provider == "gemini" else self.openai
            fallback_provider = self.openai if primary_provider == self.gemini else self.gemini
        else:
            primary_provider = self.openai

        operation_id = uuid.UUID(request.request_id) if len(request.request_id) == 36 else uuid.uuid4()

        if not self.cb.allow_request():
            raise ProviderError("Circuit breaker is OPEN. AI requests temporarily halted.", provider="router", retryable=True)

        attempt = 1
        try:
            async def call_primary():
                return await primary_provider.generate(request)

            response = await retry_with_backoff(call_primary, max_retries=settings.ai_max_retries)
            self.cb.record_success()

            await record_ai_usage(
                db, user_id, operation_id, response.provider, response.model,
                request.task_type, attempt, "success", response.latency_ms,
                response.input_tokens, response.output_tokens, None
            )
            return response
        except Exception as primary_exc:
            logger.warning(f"Primary provider failed: {primary_exc}. Attempting fallback...")
            self.cb.record_failure()

            # Fallback for text generation tasks if configured
            if request.task_type in {"QUESTION_GENERATION", "FEEDBACK_GENERATION"}:
                try:
                    attempt += 1
                    fallback_provider = self.openai if primary_provider == self.gemini else self.gemini
                    response = await fallback_provider.generate(request)
                    await record_ai_usage(
                        db, user_id, operation_id, response.provider, response.model,
                        request.task_type, attempt, "success_fallback", response.latency_ms,
                        response.input_tokens, response.output_tokens, None
                    )
                    return response
                except Exception as fallback_exc:
                    logger.error(f"Fallback provider also failed: {fallback_exc}")
                    raise ProviderError(f"Both primary and fallback providers failed: {primary_exc} | {fallback_exc}", provider="router", retryable=False)
            else:
                raise primary_exc
