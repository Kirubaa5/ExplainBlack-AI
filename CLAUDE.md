# ExplainBack AI — repository instructions

## Recovery protocol (every session)
1. Read this file.
2. Read `docs/CURRENT_STATUS.md` and `docs/SESSION_HANDOFF.md`.
3. Read `docs/NEXT_ACTIONS.md`, `docs/DECISION_LOG.md`, `docs/KNOWN_ISSUES.md`.
4. Read requirements and architecture documents relevant to the task.
5. Inspect `git status`, `git diff`, `git branch`, `git log --oneline -20` and `git remote -v`.
6. Read current phase documents and previous phase COMPLETION_REPORT (none before Phase 0).
7. Verify actual code/tests before acting. Planned is not implemented. Preserve uncommitted user work.

## Permanent constraints
- Product: ExplainBack AI. Tagline: Learn it. Explain it. Apply it. Master it.
- Student-facing only: registration/login/profile/history/personalized persistence. No administrative roles, routes, portals, teacher/institution systems, or content CRUD APIs.
- Academic content: version-controlled JSON/YAML + schema checks + developer import scripts.
- Modular monolith: HTTP → services → domain → repository/provider interfaces; infrastructure implements interfaces. Never hold a DB transaction open across external AI calls.
- React/TypeScript/Vite frontend; FastAPI/Pydantic v2/SQLAlchemy 2/PostgreSQL async backend. No unnecessary microservices, Redis, Kafka, Celery, Kubernetes.
- Hosted OpenAI and Gemini only for foundation models; no local inference, Ollama, Whisper locally, GPU workloads, PyTorch/TensorFlow training or foundation fine-tuning. Lightweight CPU Scikit-learn baselines are allowed.
- The team does NOT train provider foundation models. Research contribution is architecture, evidence validation, deterministic scoring and personalized algorithms. Never claim unmeasured superiority.
- Gemini primary assessment; OpenAI selective verification and default embeddings/STT/TTS. No automatic dual-call on every turn. Verify actual SDK/model capabilities against official docs before selecting them.
- Never mix embedding spaces. Store provider/model/revision/dimensions/normalization/index version.
- Four labels only: demonstrated, contradicted, not_demonstrated, uncertain. Missing is NOT misconception. Validate one result per targeted concept and literal transcript evidence for demonstrated/contradicted.
- LLMs classify; deterministic application code scores. Coverage = correct/required weight; accuracy = correct/(correct+wrong); multiply by 100; zero denominator yields null. Unassessed dimensions remain null.
- Voice is reliable turn-based PTT, not full-duplex realtime. Voice-only completion cannot require typing.
- UTC database timestamps; display timezone defaults Asia/Kolkata.
- Never expose provider keys to frontend, ask for secrets in chat, or commit recordings/private transcripts/restricted datasets/secrets/dependencies.
- Only Phase 0 is authorized now: specifications, schemas, validation scaffolding and repository foundation; no production app features. Future phases require a new user instruction.

## Checkpoints and Git
Update status/handoff/next actions/decisions/issues/traceability/changelog and current phase reports at meaningful checkpoints. Record exact commands and real results, including blocked/skipped tests. Use Conventional Commits. Check remote visibility/history before publishing; private repository only, never force-push. Intended remote supplied by user: `https://github.com/Kirubaa5/ExplainBlack-AI.git` (repository spelling differs from product; do not rename either implicitly).

## Foundation validation
Windows PowerShell: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Validate-Foundation.ps1`.
After installing compatible runtimes: `python -m pip install -r backend/requirements-contracts.txt`, `python -m pytest backend/tests -q`, `npm --prefix frontend install`, `npm --prefix frontend run typecheck`.
Dependency files are provisional until a successful resolver/build produces reviewed lockfiles. There is no running application in Phase 0.
