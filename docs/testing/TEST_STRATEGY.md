# Test strategy
## Phase 0 available checks
PowerShell verifies required docs/directories/env keys, phase pending statuses, JSON parseability and secret placeholders. Python tests validate strict Pydantic context/evidence/target/score contracts and JSON Schema content fixtures; TypeScript compile checks wire definitions. These require no database or provider secrets. CI runs the same checks on a supported hosted runner but is not evidence until actually run.

## Future layers
Domain unit: weighted null/rounding rules, inconsistent evidence, graph DAG/topological ordering, scheduler UTC/timezone/DST, confidence thresholds and deterministic seeding. Provider contract: fake HTTP fixtures for malformed JSON/refusal/timeouts/429/auth and embedding dimension mismatch. Integration: real PostgreSQL migrations, FK ownership, token rotation/replay, optimistic locking, concurrency budgets/idempotency, restart leases. API: cross-user UUID access returns 404, CSRF/CORS/cookies, upload signature and decoded duration, prompt injection containment. E2E: register to no-typing viva to review queue, mobile/PTT cancel, speech fallback, refresh and retry without duplicate attempts.

Real API smoke tests opt-in only, explicit small budgets and synthetic text/audio. Do not use provider health checks that incur hidden billable generation. CI default never sends student data or requires secrets. Record browser/device/runtime versions with voice tests. Mutation/property tests should target scoring and ownership before claiming correctness.

Research evaluation is separate from app tests: frozen gold labels, per-label macro F1, uncertainty/abstention and evidence validity, cost/latency, bootstrap confidence intervals grouped by learner/topic. Never report an unexecuted benchmark.
