from typing import List, Literal
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(default="ExplainBack AI", validation_alias="APP_NAME")
    app_env: Literal["development", "staging", "production"] = Field(
        default="development", validation_alias="APP_ENV"
    )
    app_debug: bool = Field(default=False, validation_alias="APP_DEBUG")
    app_host: str = Field(default="0.0.0.0", validation_alias="APP_HOST")
    app_port: int = Field(default=8000, validation_alias="APP_PORT")

    database_url: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/explainback_dev",
        validation_alias="DATABASE_URL",
    )
    db_pool_size: int = Field(default=20, validation_alias="DB_POOL_SIZE")
    db_max_overflow: int = Field(default=10, validation_alias="DB_MAX_OVERFLOW")

    secret_key: str = Field(
        default="dev_secret_key_change_in_production_min_32_bytes_long_random_string",
        validation_alias="JWT_SECRET_KEY",
    )
    access_token_expire_minutes: int = Field(default=30, validation_alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    refresh_token_expire_days: int = Field(default=7, validation_alias="REFRESH_TOKEN_EXPIRE_DAYS")
    cookie_secure: bool = Field(default=False, validation_alias="COOKIE_SECURE")
    cookie_httponly: bool = Field(default=True, validation_alias="COOKIE_HTTPONLY")
    cookie_samesite: Literal["lax", "strict", "none"] = Field(default="lax", validation_alias="COOKIE_SAMESITE")
    cors_origins: List[str] = Field(
        default=["http://localhost:5173", "http://127.0.0.1:5173"],
        validation_alias="CORS_ORIGINS",
    )

    gemini_api_key: str = Field(default="dummy_gemini_api_key_for_phase0", validation_alias="GEMINI_API_KEY")
    gemini_default_model: str = Field(default="gemini-4-hydrogen", validation_alias="GEMINI_TEXT_MODEL")
    gemini_fast_model: str = Field(default="gemini-3.8-flash", validation_alias="GEMINI_FAST_MODEL")

    openai_api_key: str = Field(default="dummy_openai_api_key_for_phase0", validation_alias="OPENAI_API_KEY")
    openai_embedding_model: str = Field(default="text-embedding-3-small", validation_alias="OPENAI_EMBEDDING_MODEL")
    openai_chat_model: str = Field(default="gpt-4o-mini", validation_alias="OPENAI_TEXT_MODEL")
    openai_stt_model: str = Field(default="whisper-1", validation_alias="OPENAI_TRANSCRIPTION_MODEL")
    openai_tts_model: str = Field(default="tts-1", validation_alias="OPENAI_TTS_MODEL")

    primary_llm_provider: Literal["gemini", "openai"] = Field(default="gemini", validation_alias="PRIMARY_LLM_PROVIDER")
    secondary_llm_provider: Literal["gemini", "openai"] = Field(default="openai", validation_alias="SECONDARY_LLM_PROVIDER")

    ai_timeout_seconds: float = Field(default=45.0, validation_alias="AI_REQUEST_TIMEOUT_SECONDS")
    ai_max_retries: int = Field(default=2, validation_alias="AI_MAX_RETRIES")
    ai_verification_enabled: bool = Field(default=True, validation_alias="AI_VERIFICATION_ENABLED")
    ai_daily_request_limit: int | None = Field(default=None, validation_alias="AI_DAILY_REQUEST_LIMIT")
    ai_monthly_budget_usd: float | None = Field(default=None, validation_alias="AI_MONTHLY_BUDGET_USD")
    max_session_turns: int = Field(default=8, validation_alias="MAX_SESSION_TURNS")

    max_audio_duration_seconds: float = Field(default=180.0, validation_alias="MAX_AUDIO_DURATION_SECONDS")
    max_audio_upload_mb: float = Field(default=10.0, validation_alias="MAX_AUDIO_UPLOAD_MB")
    audio_retention_enabled: bool = Field(default=False, validation_alias="AUDIO_RETENTION_ENABLED")

    default_timezone: str = Field(default="Asia/Kolkata", validation_alias="DEFAULT_TIMEZONE")

    @field_validator("secret_key")
    @classmethod
    val_secret(cls, v: str) -> str:
        if len(v) < 32 and not v.startswith("dev_"):
            raise ValueError("JWT_SECRET_KEY must be at least 32 bytes in production")
        return v


settings = Settings()
