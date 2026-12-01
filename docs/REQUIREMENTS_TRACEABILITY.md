# Requirements Traceability Matrix (Phase 1)

| Requirement ID | Requirement Description | Design Document / Artifact | Status |
|---|---|---|---|
| R01 | Student auth, profile, history, and resource ownership | `backend/app/api/v1/endpoints/auth.py`, `backend/app/core/security.py` | Implemented (Phase 1) |
| R02 | Student-only scope (no admin/teacher/institution entities) | `CLAUDE.md`, `backend/app/models/models.py` | Enforced (Phase 1) |
| R03 | Modular monolith and inverted provider ports; no AI in transactions | `backend/app/providers/`, `backend/app/database/session.py` | Implemented (Phase 1) |
| R04 | Gemini primary, OpenAI selective verification/fallback | `backend/app/providers/router.py`, `gemini_provider.py`, `openai_provider.py` | Implemented (Phase 1) |
| R05 | Strict 4-label assessment, exact targets, transcript evidence | `backend/app/schemas/assessment.py` | Specified & Contracted |
| R06 | Deterministic weighted coverage/accuracy and separate uncertainty | `backend/app/schemas/assessment.py` | Specified & Contracted |
| R07 | UUID/FK/ownership/UTC relational design across 26 entities | `backend/app/models/models.py`, `alembic/` | Implemented (Phase 1) |
| R08 | VOICE/TEXT/HYBRID, 12-state FSM, hosted STT/TTS, PTT | `docs/architecture/VOICE_ARCHITECTURE.md` | Specified |
| R09 | Versioned content, validation/import workflow, 3 subjects x 10 topics | `knowledge_base/` | Specified & Drafted |
| R10 | Configured verified model IDs, secret isolation, quota/budget | `backend/app/core/config.py`, `backend/app/providers/usage.py` | Implemented (Phase 1) |
| R11 | Confidence calibration, gap graph, practical challenge, scheduling, analytics | `backend/app/api/` | Specified |
| R12 | Hosted embedding index namespaces prevent incompatible mixing | `backend/app/providers/embeddings.py` | Implemented (Phase 1) |
| R13 | Five research baselines, annotations, leakage-safe experiments | `docs/research/`, `docs/ml/` | Specified |
| R14 | Responsive accessible student UI with prescribed frontend stack | `docs/ui-ux/DESIGN_SYSTEM.md` | Specified |
| R15 | Security, consent, retention, safe audio, limits, idempotency | `backend/app/core/security.py`, `backend/app/providers/usage.py` | Implemented (Phase 1) |
| R16 | Private Git, Docker/Compose design, CI, PowerShell checks | `docker-compose.yml`, `.github/workflows/backend.yml`, `scripts/` | Implemented (Phase 1) |
| R17 | Persistent docs, 8 phases, reports, recovery procedure | `docs/phases/`, `docs/CURRENT_STATUS.md` | Updated (Phase 1) |
| R18 | Ordinary hardware; no local LLM/Whisper/GPU/training | `backend/app/providers/` | Enforced (Phase 1) |
