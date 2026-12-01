# ExplainBack AI

> **Learn it. Explain it. Apply it. Master it.**

ExplainBack AI is an advanced intelligent tutoring system powered by the **Feynman Technique**. It transforms passive studying into active explanation-based mastery through voice-first conversational AI, automated concept extraction, evidence-grounded semantic assessment, knowledge gap mapping, illusion of understanding detection, and adaptive spaced repetition.

---

## 🚀 The Five Flagship Features

1. **Teach the AI (Voice & Text Assessment)**: Explain core concepts in your own words via push-to-talk voice (OpenAI Whisper STT) or text. The AI acts as a curious learner asking adaptive follow-up questions.
2. **Illusion of Understanding Detection**: Bridge the gap between overconfidence and actual performance by comparing pre-assessment self-confidence with post-assessment coverage and accuracy.
3. **Knowledge Gap Mapping**: Automatically construct directed acyclic graphs (DAGs) of prerequisite concepts using NetworkX to pinpoint root misconceptions and generate remedial learning paths.
4. **Real-World Application Challenges**: Test understanding beyond simple recall with scenario-based reasoning, algorithm selection, debugging, and code explanation challenges.
5. **Intelligent Memory & Spaced Repetition**: Ensure long-term retention using a deterministic spaced repetition review engine with adaptive intervals (`[1, 3, 7, 14, 30]` days).

---

## 🏛️ Architecture & Technology Stack
- **Backend**: Python 3.11, FastAPI, Pydantic v2, SQLAlchemy 2 (Async), PostgreSQL 15, Alembic.
- **AI Providers**: Google Gemini (Primary Concept Assessment) & OpenAI GPT / Whisper / TTS (Secondary Verification, STT, TTS, Embeddings).
- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS, Zustand, TanStack Query, Recharts, React Flow.
- **ML & Analytics**: Scikit-learn (TF-IDF + Logistic Regression baseline), NetworkX (Knowledge Graphs), NumPy (Vector similarity search).

---

## 🛠️ Quick Start & Installation

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- OpenAI API Key & Google Gemini API Key

### 1. Configure Environment
```bash
cp .env.example .env
```
Set your API keys and configuration in `.env`.

### 2. Run with Docker Compose
```bash
docker-compose up -d
```
- **Frontend**: `http://localhost:3000`
- **Backend API & Swagger Docs**: `http://localhost:8000/docs`

### 3. Run Tests
```bash
cd backend
python -m pytest tests
```
*(All 33 unit tests pass successfully).*

---

## 📚 Documentation Index
- **API Documentation**: [docs/api/API_CONTRACTS.md](docs/api/API_CONTRACTS.md)
- **Database Schema**: [docs/database/DATABASE_DESIGN.md](docs/database/DATABASE_DESIGN.md)
- **Research Methodology**: [docs/research/PROPOSED_METHODOLOGY.md](docs/research/PROPOSED_METHODOLOGY.md)
- **Experimental Results**: [docs/research/EXPERIMENTAL_RESULTS.md](docs/research/EXPERIMENTAL_RESULTS.md)
- **Client Handover**: [docs/handover/HANDOVER_CHECKLIST.md](docs/handover/HANDOVER_CHECKLIST.md)

---

## 📄 License & Attribution
Private academic project for ExplainBack AI.
🤖 Generated with [Claude Code](https://claude.com/claude-code)
