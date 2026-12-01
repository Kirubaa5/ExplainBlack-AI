# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to Semantic Versioning.

## [0.2.0] — 2026-12-01 (Phase 1 Backend Infrastructure & AI Providers)
### Added
- FastAPI bootstrap (`main.py`, config, structured logging, correlation ID middleware, exception handling, CORS, lifespan).
- System health probes (`/health/live`, `/health/ready`, `/api/v1/system/status`).
- PostgreSQL SQLAlchemy 2.x async models for all 26 entities, session factory, and Alembic configuration.
- Docker Compose configuration for PostgreSQL (`docker-compose.yml`).
- Student authentication endpoints (`/auth/register`, `/auth/login`, `/auth/refresh`, `/auth/logout`, `/auth/me`, `/users/me`) with Argon2id hashing and HttpOnly refresh cookies.
- Dual AI provider module (`base.py`, `schemas.py`, `openai_provider.py`, `gemini_provider.py`, `embeddings.py`, `speech.py`, `router.py`, `retry.py`, `circuit_breaker.py`, `usage.py`, `errors.py`) with official OpenAI and Google GenAI SDK integration, circuit breaker, bounded backoff retry, and cost tracking.
- Backend unit test suite (`backend/tests/test_backend.py`), developer startup script (`scripts/Start-Backend.ps1`), and GitHub Actions CI workflow (`backend.yml`).

## [0.1.0] — 2026-12-01 (Phase 0 Technical Foundation)
### Added
- Repository initialization and multi-session recovery protocol.
- Architecture, database, API, research, academic, and phase planning documentation.
- Executable Pydantic assessment contract and knowledge base validators.
