# API Error Codes & Handling Specification

## 1. Standard Error Response Schema
All API error responses adhere to a unified Pydantic error schema:
```json
{
  "error": {
    "code": "AUTHENTICATION_EXPIRED",
    "message": "The provided JWT access token has expired.",
    "details": {
      "expired_at": "2026-12-01T12:00:00Z"
    },
    "request_id": "req_uuid_v4_string"
  }
}
```

---

## 2. Error Code Registry

| Error Code | HTTP Status | Description & Recovery Action |
|------------|-------------|-------------------------------|
| `UNAUTHORIZED` | 401 Unauthorized | Missing or invalid JWT token. Redirect to login. |
| `FORBIDDEN` | 403 Forbidden | User lacks ownership of requested resource UUID. |
| `VALIDATION_ERROR` | 422 Unprocessable Entity | Pydantic v2 / Zod validation failure. Correct input payload. |
| `AI_PROVIDER_TIMEOUT` | 504 Gateway Timeout | External AI vendor (Gemini/OpenAI) took too long. Retry with fallback. |
| `AUDIO_UPLOAD_TOO_LARGE` | 413 Payload Too Large | Audio upload exceeds `MAX_AUDIO_UPLOAD_SIZE_MB = 25`. |
| `STT_TRANSCRIPTION_FAILED` | 502 Bad Gateway | OpenAI Whisper failed to transcribe audio. Retry or use text mode. |
| `DB_LEASE_EXPIRED` | 503 Service Unavailable | Asynchronous operation lease expired. Polling client must re-initiate. |
| `RATE_LIMIT_EXCEEDED` | 429 Too Many Requests | Student API quota or request rate limit reached. Wait before retrying. |
