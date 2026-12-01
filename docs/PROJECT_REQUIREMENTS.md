# Requirements baseline
Status legend: specified = documented design; scaffolded = executable contract/check only; implemented = working application (none in Phase 0).

| ID | Verifiable requirement | Implementation phase |
|---|---|---|
| R01 | Student registration/login/rotating refresh/profile/history, ownership on every personal resource | 1,5 |
| R02 | Student-only scope, no admin/teacher/institution entities or CRUD routes | All |
| R03 | Modular monolith and inverted provider/repository ports; no AI inside transactions | 1 |
| R04 | Gemini primary, OpenAI selective verification/fallback; four provider interfaces | 1,2 |
| R05 | Strict four-label result, exact target set, known IDs, transcript evidence, server provenance | 2 |
| R06 | Deterministic weighted coverage/accuracy and separate uncertainty/missing; null unassessed dimensions | 2,4 |
| R07 | UUID/FK/ownership/UTC relational design across 27 requested tables and migration plan | 1,2,4 |
| R08 | VOICE/TEXT/HYBRID, 12-state FSM, hosted STT/TTS, PTT and no-typing completion | 3,5 |
| R09 | Versioned content, validation/import workflow, 3 subjects x ~10 topics | 2 |
| R10 | Configurable verified model IDs, secret isolation, timeouts/retries/quota/budget | 1 |
| R11 | Confidence calibration, gap graph, practical challenge, scheduling, student analytics | 4,5 |
| R12 | Hosted embedding index namespaces prevent incompatible vectors mixing | 2 |
| R13 | Five research baselines, annotations and leakage-safe experiments, honest pending sources | 6 |
| R14 | Responsive accessible student UI with prescribed frontend stack | 5 |
| R15 | Security, consent, retention, safe audio, resource limits, idempotency, provider observability | 1-7 |
| R16 | Private Git, Docker/Compose design, GitHub Actions and PowerShell development checks | 0,1,7 |
| R17 | Persistent docs, eight phases, reports, recovery procedure, actual Git/test evidence | All |
| R18 | Ordinary hardware; no local LLM/Whisper/GPU/training/fine-tuning | All |

Nonfunctional budgets (initial engineering targets, not measured results): max 8 turns; input audio <=180 seconds and <=10 MiB; AI timeout 45 seconds per provider attempt; at most 2 retries within operation deadline; UTC storage and Asia/Kolkata display default. Budget/quota unset values must disable paid AI until explicitly configured, not mean unlimited. Voice usability/accessibility and latency targets are validated in Phase 6 before claiming them.
