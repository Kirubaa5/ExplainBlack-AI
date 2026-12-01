# Decision log
| ID | Date | Decision | Reason / consequence |
|---|---|---|---|
| D001 | 2026-12-01 | Student-only modular monolith | College-scale maintainability; no admin scope |
| D002 | 2026-12-01 | Hosted OpenAI/Gemini, CPU baselines | Consumer hardware; honest contribution boundary |
| D003 | 2026-12-01 | Four labels, validated evidence, deterministic scores | Separate omission from contradiction; avoid authoritative LLM grades |
| D004 | 2026-12-01 | Full required rubric is coverage denominator | Targeting easy subset cannot inflate complete mastery |
| D005 | 2026-12-01 | uncertainty_weight is uncertain required weight / full required weight | Unit interval, distinct from raw weight and missing concepts |
| D006 | 2026-12-01 | Immutable version-pinned JSON content and developer imports | Reproducibility without administrative website |
| D007 | 2026-12-01 | Separate DB reservations/AI calls/finalization | Short transactions, concurrency-safe budgets/idempotency |
| D008 | 2026-12-01 | Turn-based PTT and optional transcript approval | Reliable no-typing workflow, no full-duplex claim |
| D009 | 2026-12-01 | No dependency locks until compatible runtime resolution | Required runtimes absent; documentation verification alone is insufficient |
| D010 | 2026-12-01 | Nested explainback-ai root on docs/phase-0 | Empty provided directory, preserve workspace; branch before initial commit |
| D011 | 2026-12-01 | Use user-supplied ExplainBlack-AI remote only after history/privacy inspection | Preserve remote history; permission blocked inspection; never force-push |
| D012 | 2026-12-01 | Phase 0 contracts/fixtures only, no app bootstrap | Enforce phase boundary |
| D013 | 2026-12-01 | FastAPI lifespan manager, Pydantic v2 settings, async SQLAlchemy 2.x | Modern asynchronous Python stack for modular monolith backend |
| D014 | 2026-12-01 | Argon2id password hashing and HttpOnly secure refresh cookies | Industry-standard credential protection and session rotation |
| D015 | 2026-12-01 | Official OpenAI SDK and Google GenAI SDK integration with circuit breaker | Resilient dual-provider architecture with fallback and usage tracking |
