from typing import Any, Dict, Literal, Type
from pydantic import BaseModel, Field


class ProviderRequest(BaseModel):
    task_type: Literal[
        "CONCEPT_ASSESSMENT",
        "MISCONCEPTION_VERIFICATION",
        "QUESTION_GENERATION",
        "PRACTICAL_ASSESSMENT",
        "FEEDBACK_GENERATION",
        "EMBEDDING",
        "TRANSCRIPTION",
        "SPEECH_SYNTHESIS",
    ]
    system_instruction: str
    user_content: str
    response_schema: Type[BaseModel] | None = None
    model_override: str | None = None
    prompt_version: str = Field(default="v1.0.0")
    request_id: str
    maximum_output_tokens: int = Field(default=2048)


class ProviderResponse(BaseModel):
    parsed_output: Any
    provider: str
    model: str
    provider_request_id: str | None = None
    latency_ms: int
    input_tokens: int | None = None
    output_tokens: int | None = None
    finish_status: str
    usage_metadata: Dict[str, Any] | None = None
