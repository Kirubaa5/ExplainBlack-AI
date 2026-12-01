# Phase 1 - Backend infrastructure and dual AI providers

## Entry
Prior phase completion report and explicit authorization; reconcile actual implementation with handoff.

## Work packages
- [ ] Install Python 3.11/3.12, Node supported by current Vite, Docker and gh; verify private remote
- [ ] Resolve and test dependencies; create reviewed lockfiles
- [ ] Implement Pydantic Settings fail-fast configuration and FastAPI app health/readiness
- [ ] Create async SQLAlchemy unit-of-work and staged Alembic auth/content/provenance tables
- [ ] Implement student auth/refresh rotation/profile ownership
- [ ] Implement official Gemini/OpenAI adapters and provider ports with mocks
- [ ] Implement atomic quotas, usage reservations, retries and safe logging

## Exit
Each task has traceable evidence, actual test commands/results and updated recovery documents. Record limitations and blockers. Commit reviewed work using Conventional Commits; push only to inspected private remote when permitted. No future features may be claimed implemented.

## Boundary
Deliver only this phase; keep deferred features marked pending.
