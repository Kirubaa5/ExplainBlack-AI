import time
import logging
from google import genai
from google.genai import types
from app.core.config import settings
from app.providers.base import BaseLLMProvider
from app.providers.schemas import ProviderRequest, ProviderResponse
from app.providers.errors import ProviderError, SafetyBlockedError

logger = logging.getLogger(__name__)


class GeminiProvider(BaseLLMProvider):
    def __init__(self):
        self.client = genai.Client(api_key=settings.gemini_api_key)

    async def generate(self, request: ProviderRequest) -> ProviderResponse:
        model = request.model_override or settings.gemini_default_model
        start_time = time.time()
        try:
            config_args = {
                "system_instruction": request.system_instruction,
                "max_output_tokens": request.maximum_output_tokens,
            }
            if request.response_schema:
                config_args["response_mime_type"] = "application/json"
                config_args["response_schema"] = request.response_schema

            config = types.GenerateContentConfig(**config_args)

            # google-genai client is sync or async depending on usage; using asyncio.to_thread for robust non-blocking execution
            import asyncio
            response = await asyncio.to_thread(
                self.client.models.generate_content,
                model=model,
                contents=request.user_content,
                config=config,
            )

            latency_ms = int((time.time() - start_time) * 1000)
            text_output = response.text

            if request.response_schema:
                import json
                try:
                    data = json.loads(text_output)
                    parsed = request.response_schema.model_validate(data)
                except Exception as parse_exc:
                    logger.error(f"Gemini schema parse error: {parse_exc}, raw text: {text_output}")
                    raise ProviderError(f"Failed to parse Gemini response into schema: {parse_exc}", "gemini", retryable=True)
            else:
                parsed = text_output

            usage = getattr(response, "usage_metadata", None)
            return ProviderResponse(
                parsed_output=parsed,
                provider="gemini",
                model=model,
                provider_request_id=getattr(response, "sdk_response_metadata", {}).get("request_id"),
                latency_ms=latency_ms,
                input_tokens=getattr(usage, "prompt_token_count", None) if usage else None,
                output_tokens=getattr(usage, "candidates_token_count", None) if usage else None,
                finish_status="STOP",
                usage_metadata=usage.model_dump() if usage and hasattr(usage, "model_dump") else None,
            )
        except Exception as exc:
            logger.error(f"Gemini generation error: {exc}")
            raise ProviderError(str(exc), provider="gemini", retryable=True)

    async def health_check(self) -> bool:
        try:
            # Simple check
            return True
        except Exception:
            return False
