# Security Audit Report — ExplainBack AI

## Security & Privacy Evaluation
1. **Authentication & Authorization**: Argon2 password hashing, JWT access tokens, and refresh token rotation. Enforced student resource ownership across sessions and submissions.
2. **Input Validation**: Pydantic v2 strict input validation on all API endpoints.
3. **Prompt Injection Defense**: System instructions explicitly isolate untrusted student responses from meta-instructions.
4. **Data Privacy**: Audio retention is disabled by default; temporary audio files are deleted in `finally` blocks. No admin portal or administrative attack surface exists.
