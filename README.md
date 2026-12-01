# ExplainBack AI
**Learn it. Explain it. Apply it. Master it.**

Academic title: **ExplainBack AI: An Adaptive AI Framework for Conceptual Understanding Assessment, Misconception Detection and Personalized Knowledge Retention Through Student Explanations.**

## Current deliverable
Phase 0 technical foundation only. No running application, authentication service, migrations, provider integration or evaluated ML system is implemented. See [status](docs/CURRENT_STATUS.md), [handoff](docs/SESSION_HANDOFF.md) and [requirements](docs/PROJECT_REQUIREMENTS.md).

The student-only product will provide Teach the AI, Illusion of Understanding Detection, Knowledge Gap Mapping, Real-World Application Challenge and Intelligent Memory and Review. It distinguishes demonstrated concepts, explicit contradictions, missing knowledge and insufficient evidence instead of treating all similarity failures as misconceptions.

## Repository
- `frontend/src/contracts`: TypeScript wire definitions, not UI.
- `backend/app/schemas`: strict Pydantic assessment specifications; `backend/tests`: synthetic contract tests.
- `knowledge_base`: schema, three example topic fixtures, 30-topic curriculum manifest; not a completed curriculum.
- `docs`: architecture, ER model/data dictionary, APIs, research, academic and eight-phase plans.
- `scripts`: Windows development checks, content validation and contract export; no content importer yet.
- `ml`: reserved CPU-only baseline/research workspaces; no datasets/results.
- `infrastructure`: deployment design only; no runnable app container yet.

## Validate the foundation
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Validate-Foundation.ps1
# Requires Python 3.11 or 3.12 installed separately:
python -m venv .venv
.\.venv\Scripts\python -m pip install -r backend/requirements-contracts.txt
.\.venv\Scripts\python -m pytest backend/tests -q
.\.venv\Scripts\python scripts/validate_content.py
# Requires Node meeting current Vite requirements; no app starts:
npm --prefix frontend install
npm --prefix frontend run typecheck
```
Dependency ranges are provisional; resolve, validate and review lockfiles in Phase 1. No provider keys or database are needed for these offline checks. Copy `.env.example` to `.env` only when configuring Phase 1 locally; never paste secrets into chat or put them in frontend variables.

## Scope and integrity
Hosted pretrained OpenAI/Gemini models are not trained by this project. Deterministic code owns numerical scores. No admin or teacher portal, GPU/local foundation model, unrestricted student data collection or claims of proven research superiority.

The intended private GitHub remote is `https://github.com/Kirubaa5/ExplainBlack-AI.git`. Remote visibility/history and publishing are not yet verified; [manual steps](docs/GITHUB_SETUP.md). Product spelling remains ExplainBack AI.
