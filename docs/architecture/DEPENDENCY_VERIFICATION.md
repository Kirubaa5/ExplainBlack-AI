# Dependency Verification & Compatibility Matrix

Date: 2026-12-01

## 1. Environment Status & Verification Log
* **Local Machine State:** Python, Node.js, npm, GitHub CLI (`gh`), Docker, and PowerShell Core (`pwsh`) are not installed in the local environment. Windows PowerShell 5.1 and Git are available.
* **Provisional Status:** All dependency ranges and version specifications are documented as provisional. **No version locks are imposed** prior to successful resolver execution. No installed claims are made.
* **Verification Log & Methodology:**
  * *SDK Page Verification:* Official repository documentation and API reference pages were fetched via web sources to confirm helper methods and model availability.
  * *Runtime Compatibility Status:* Runtime execution and package interoperability are *untested* in the local environment due to missing interpreter binaries. Merely verifying documentation pages does not constitute runtime compatibility proof.

---

## 2. Backend Tech Stack & SDK Helper Verification
* **Language Runtime:** Python 3.11 / 3.12 (Provisional range: `>=3.11` without upper lock) *(Page Verified, Runtime Untested)*
* **API Framework:** FastAPI (`>=0.110.0` without upper lock) *(Page Verified, Runtime Untested)*
* **Data Validation:** Pydantic v2 (`>=2.6.0` without upper lock) *(Page Verified, Runtime Untested)*
* **ORM & Database:** SQLAlchemy 2.0 (`>=2.0.25` without upper lock) with async support (`asyncpg`) *(Page Verified, Runtime Untested)*
* **AI SDKs & Official Helpers:**
  * **OpenAI Python SDK:** `openai` (Repository: [GitHub openai/openai-python](https://github.com/openai/openai-python)). Official structured output helpers: `client.chat.completions.parse` and `client.responses.parse(..., text_format=YourModel)`. *(Page Verified, Runtime Untested)*
  * **Google GenAI Python SDK:** `google-genai` (Repository: [GitHub googleapis/python-genai](https://github.com/googleapis/python-genai)). Stable General Availability SDK for Gemini models with Pydantic structured output integration via `GenerateContentConfig`. *(Page Verified, Runtime Untested)*
* **Lightweight Baselines:** Scikit-learn (`>=1.4.0`) for CPU-based TF-IDF and baseline classifiers. *(Page Verified, Runtime Untested)*

---

## 3. Frontend Tech Stack & Compatibility Matrix
* **Framework / Bundler:** React 18+ / Vite (`react>=18.3.0`, `vite>=5.2.0`) *(Page Verified, Runtime Untested)*
* **Styling & UI:** Tailwind CSS (`>=3.4.0`) and shadcn/ui component patterns. *(Page Verified, Runtime Untested)*
* **TypeScript:** (`>=5.4.0`) *(Page Verified, Runtime Untested)*

---

## 4. Model ID Candidates & Hosted Endpoints (Config Blank Default)
* **OpenAI Models:** `gpt-4o`, `gpt-4o-mini`, `text-embedding-3-small`.
* **Google Gemini Models:** `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-3.8-flash`. (Verified via [Google AI Studio Model Documentation](https://aistudio.google.com/docs/models), observed Dec 2026).
* **Audio / STT / TTS:** OpenAI Whisper API / hosted TTS endpoints.
