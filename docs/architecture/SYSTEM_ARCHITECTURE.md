# System Architecture Specification

## 1. Executive Summary & Architectural Paradigm
Explain Back AI is built as a **Student-Only Modular Monolith** combining a Python backend (FastAPI, Pydantic v2, SQLAlchemy, PostgreSQL) and a Single Page Application frontend (React, TypeScript, Vite, Tailwind CSS, shadcn/ui, React Router, Zustand, TanStack Query, React Hook Form, Zod, `@xyflow/react`, Recharts). 

The system enforces strict modular boundaries within a single deployable artifact, avoiding microservices, Redis, Celery, local inference, GPU runners, and administrative service layers. All external AI calls (Gemini, OpenAI) are strictly executed **outside** database transactions. Content and prompt versions are pinned per user session to ensure deterministic evaluation and grading consistency.

---

## 2. High-Level System Architecture Diagram (Mermaid)

```mermaid
graph TD
    subgraph Client [React SPA Frontend]
        Router[React Router]
        State[Zustand Store]
        Query[TanStack Query]
        UI[Tailwind & shadcn/ui]
        Flow[@xyflow/react Graph Canvas]
        Chart[Recharts Analytics]
    end

    subgraph Backend [FastAPI Modular Monolith]
        API[API Router / Middleware]
        
        subgraph Core Modules
            Auth[auth Module]
            Knowledge[knowledge Module]
            Provider[provider Module]
            Retrieval[retrieval Module]
            Assessment[assessment Module]
            Conversation[conversation Module]
            Speech[speech Module]
            Confidence[confidence Module]
            Graph[graph Module]
            Challenges[challenges Module]
            Review[review Module]
            Analytics[analytics Module]
            Usage[usage Module]
            OfflineML[offline ML Module]
        end

        DB[(PostgreSQL Database)]
    end

    subgraph External AI Services
        Gemini[Google Gemini API]
        OpenAI[OpenAI API]
    end

    Client -->|HTTP/REST / WebSocket PTT| API
    API --> Auth
    API --> Knowledge
    API --> Provider
    API --> Retrieval
    API --> Assessment
    API --> Conversation
    API --> Speech
    API --> Confidence
    API --> Graph
    API --> Challenges
    API --> Review
    API --> Analytics
    API --> Usage
    API --> OfflineML

    Provider -->|Structured Prompt / Text| Gemini
    Provider -->|Embeddings / STT / TTS / Fallback| OpenAI
    Core Modules -->|Async SQLAlchemy / DB Lease Recovery| DB
```

---

## 3. Modular Monolith Boundary Definitions
The backend is structured into 14 distinct Python packages under `app/modules/`. Each module encapsulates its own routers, models, schemas, services, and business logic, with explicit interface contracts between modules.

1. **`auth`**: Manages student authentication, JWT sessions, refresh cookie rotation, CSRF/CORS protection, and user ownership context.
2. **`knowledge`**: Manages curriculum topics, concepts, stable concept keys, and versioned learning materials.
3. **`provider`**: Encapsulates external AI vendor integrations (Gemini and OpenAI) adhering to exact interface signatures and handling out-of-transaction calls.
4. **`retrieval`**: Handles vector embeddings storage, semantic similarity search, and context grounding for student explanations.
5. **`assessment`**: Evaluates student explanations, computes deterministic scores (`Wcorrect / Wtotal` coverage and `Wcorrect / (Wcorrect + Wwrong)` accuracy), and tracks uncertainty weights.
6. **`conversation`**: Manages interactive dialogue state, follow-up probing questions, and session turn histories.
7. **`speech`**: Manages audio transcription (OpenAI Whisper) and speech synthesis (OpenAI TTS) with browser speech synthesis fallback.
8. **`confidence`**: Captures student self-assessed confidence ratings and maps them against objective evaluation metrics.
9. **`graph`**: Manages concept dependency graphs, prerequisite mapping, and mastery state nodes rendered via `@xyflow/react`.
10. **`challenges`**: Generates targeted follow-up challenges, misconception remediation exercises, and practical application tasks.
11. **`review`**: Implements spaced repetition schedules, review queues, and concept refresh prompts.
12. **`analytics`**: Aggregates learning telemetry, score trends, and performance summaries rendered via Recharts.
13. **`usage`**: Monitors API token consumption, request counts, and student quota tracking without queue infrastructure.
14. **`offline ML`**: Provides local fallback embedding caching and lightweight client-side heuristic checks without local GPU training infrastructure.

---

## 4. Technical Stack & Infrastructure Constraints
- **Language & Runtime**: Python 3.11+ (Backend), Node.js 20+ / TypeScript 5+ (Frontend).
- **Backend Framework**: FastAPI with Pydantic v2 data validation and strict serialization models.
- **ORM & Database**: SQLAlchemy 2.0 (asyncio) with PostgreSQL 15+. No Redis, no Celery, no message queues. Asynchronous operations utilize database lease recovery patterns.
- **Frontend Stack**: Vite, React 18+, TypeScript, Tailwind CSS, shadcn/ui component primitives, React Router, Zustand for local/session state, TanStack Query for server state caching, React Hook Form + Zod for form validation, `@xyflow/react` for concept maps, Recharts for analytics dashboards.
- **AI Integration Boundaries**:
  - Gemini: Assessment, structured question generation, misconception detection, practical challenges.
  - OpenAI: Selective verification, text fallback, vector embeddings, Whisper STT, TTS, browser synthesis fallback. No automatic Gemini STT.
  - All AI calls occur strictly outside PostgreSQL transaction blocks to prevent connection pool exhaustion and transaction lockups.
- **Session Versioning**: Every learning session explicitly pins `content_version` and `prompt_version` to guarantee reproducible grading and evaluation across curriculum updates.
