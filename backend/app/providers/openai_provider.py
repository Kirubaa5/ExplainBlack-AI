import time
import logging
from openai import AsyncOpenAI
from app.core.config import settings
from app.providers.base import BaseLLMProvider
from app.providers.schemas import ProviderRequest, ProviderResponse
from app.providers.errors import ProviderError, RateLimitError, TimeoutError

logger = logging.getLogger(__name__)


class OpenAIProvider(BaseLLMProvider):
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def generate(self, request: ProviderRequest) -> ProviderResponse:
        model = request.model_override or settings.openai_chat_model
        start_time = time.time()
        try:
            if request.response_schema:
                completion = await self.client.beta.chat.completions.parse(
                    model=model,
                    messages=[
                        {"role": "system", "content": request.system_instruction},
                        {"role": "user", "content": request.user_content},
                    ],
                    response_format=request.response_schema,
                    max_tokens=request.maximum_output_tokens,
                    timeout=settings.ai_timeout_seconds,
                )
                parsed = completion.choices[0].message.parsed
                finish_status = completion.choices[0].finish_reason
            else:
                completion = await self.client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": request.system_instruction},
                        {"role": "user", "content": request.user_content},
                    ],
                    max_tokens=request.maximum_output_tokens,
                    timeout=settings.ai_timeout_seconds,
                )
                parsed = completion.choices[0].message.content
                finish_status = completion.choices[0].finish_reason

            latency_ms = int((time.time() - start_time) * 1000)
            usage = completion.usage
            return ProviderResponse(
                parsed_output=parsed,
                provider="openai",
                model=model,
                provider_request_id=completion.id,
                latency_ms=latency_ms,
                input_tokens=usage.prompt_tokens if usage else None,
                output_tokens=usage.completion_tokens if usage else None,
                finish_status=finish_status,
                usage_metadata=usage.model_dump() if usage else None,
            )
        except Exception as exc:
            logger.error(f"OpenAI generation error: {exc}")
            raise ProviderError(str(exc), provider="openai", retryable=True)

    async def health_check(self) -> bool:
        try:
            await self.client.models.list()
            return True
        except Exception:
            return False
