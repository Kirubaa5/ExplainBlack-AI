# Requirements Traceability Matrix (Phase 0)

| Requirement ID | Requirement Description | Design Document / Artifact | Status |
|---|---|---|---|
| R01 | Student auth, profile, history, and resource ownership | `docs/api/API_CONTRACTS.md`, `docs/architecture/SECURITY_ARCHITECTURE.md` | Specified (Phase 0) |
| R02 | Student-only scope (no admin/teacher/institution entities) | `CLAUDE.md`, `docs/PROJECT_SCOPE.md` | Enforced (Phase 0) |
| R03 | Modular monolith and inverted provider ports; no AI in transactions | `docs/architecture/SYSTEM_ARCHITECTURE.md`, `DATA_FLOW.md` | Specified (Phase 0) |
| R04 | Gemini primary, OpenAI selective verification/fallback | `docs/ai/PROVIDER_ROUTING.md`, `AI_PROVIDER_ARCHITECTURE.md` | Specified (Phase 0) |
| R05 | Strict 4-label assessment, exact targets, transcript evidence | `backend/app/schemas/assessment.py`, `STRUCTURED_OUTPUTS.md` | Specified & Contracted (Phase 0) |
| R06 | Deterministic weighted coverage/accuracy and separate uncertainty | `backend/app/schemas/assessment.py`, `ASSESSMENT_ALGORITHM.md` | Specified & Contracted (Phase 0) |
| R07 | UUID/FK/ownership/UTC relational design across 26 entities | `docs/database/DATABASE_DESIGN.md`, `ER_DIAGRAM.md`, `DATA_DICTIONARY.md` | Specified (Phase 0) |
| R08 | VOICE/TEXT/HYBRID, 12-state FSM, hosted STT/TTS, PTT | `docs/architecture/VOICE_ARCHITECTURE.md`, `VOICE_EXPERIENCE.md` | Specified (Phase 0) |
| R09 | Versioned content, validation/import workflow, 3 subjects x 10 topics | `knowledge_base/schemas/topic.schema.json`, `curriculum.json` | Specified & Drafted (Phase 0) |
| R10 | Configured verified model IDs, secret isolation, quota/budget | `docs/ai/COST_CONTROL.md`, `.env.example` | Specified (Phase 0) |
| R11 | Confidence calibration, gap graph, practical challenge, scheduling, analytics | `docs/api/API_CONTRACTS.md`, `MASTER_ROADMAP.md` | Specified (Phase 0) |
| R12 | Hosted embedding index namespaces prevent incompatible mixing | `docs/ai/EMBEDDING_STRATEGY.md` | Specified (Phase 0) |
| R13 | Five research baselines, annotations, leakage-safe experiments | `docs/research/`, `docs/ml/` | Specified (Phase 0) |
| R14 | Responsive accessible student UI with prescribed frontend stack | `docs/ui-ux/DESIGN_SYSTEM.md`, `PAGE_INVENTORY.md` | Specified (Phase 0) |
| R15 | Security, consent, retention, safe audio, limits, idempotency | `docs/architecture/SECURITY_ARCHITECTURE.md`, `COST_CONTROL.md` | Specified (Phase 0) |
| R16 | Private Git, Docker/Compose design, CI, PowerShell checks | `.github/workflows/`, `infrastructure/README.md`, `scripts/` | Specified & Scaffolding (Phase 0) |
| R17 | Persistent docs, 8 phases, reports, recovery procedure | `CLAUDE.md`, `docs/phases/`, `docs/CURRENT_STATUS.md` | Completed (Phase 0) |
| R18 | Ordinary hardware; no local LLM/Whisper/GPU/training | `CLAUDE.md`, `docs/PROJECT_CONTEXT.md` | Enforced (Phase 0) |
