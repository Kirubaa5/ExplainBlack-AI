import logging
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import AIRequestRecord, AIUsageLog
import uuid

logger = logging.getLogger(__name__)

# Dated price catalog estimates (USD per 1M tokens or per audio minute)
PRICING = {
    "gemini-4-hydrogen": {"input": 1.25, "output": 5.00},
    "gemini-3.8-flash": {"input": 0.075, "output": 0.30},
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "text-embedding-3-small": {"input": 0.02, "output": 0.0},
    "whisper-1": {"audio_minute": 0.006},
    "tts-1": {"character": 0.000015},
}


def calculate_cost(model: str, input_tokens: int | None, output_tokens: int | None, audio_seconds: float | None) -> float:
    rates = PRICING.get(model, {"input": 0.50, "output": 1.50})
    cost = 0.0
    if input_tokens and "input" in rates:
        cost += (input_tokens / 1_000_000) * rates["input"]
    if output_tokens and "output" in rates:
        cost += (output_tokens / 1_000_000) * rates["output"]
    if audio_seconds and "audio_minute" in rates:
        cost += (audio_seconds / 60.0) * rates["audio_minute"]
    return round(cost, 6)


async def record_ai_usage(
    db: AsyncSession,
    user_id: uuid.UUID | None,
    operation_id: uuid.UUID,
    provider: str,
    model: str,
    task_type: str,
    attempt_number: int,
    status: str,
    latency_ms: int,
    input_tokens: int | None,
    output_tokens: int | None,
    audio_seconds: float | None,
) -> None:
    try:
        request_record = AIRequestRecord(
            operation_id=operation_id,
            user_id=user_id,
            provider=provider,
            model=model,
            task_type=task_type,
            attempt_number=attempt_number,
            status=status,
            latency_ms=latency_ms,
        )
        db.add(request_record)
        await db.flush()

        cost = calculate_cost(model, input_tokens, output_tokens, audio_seconds)
        if user_id:
            usage_log = AIUsageLog(
                request_id=request_record.request_id,
                user_id=user_id,
                input_tokens=input_tokens,
                output_tokens=output_tokens,
                audio_seconds=audio_seconds,
                estimated_cost_usd=cost,
            )
            db.add(usage_log)
            await db.flush()
    except Exception as exc:
        logger.error(f"Failed to record AI usage: {exc}")
