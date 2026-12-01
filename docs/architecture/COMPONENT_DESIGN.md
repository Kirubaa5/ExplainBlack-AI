# Component Design Specification

## 1. Modular Internal Architecture
Each of the 14 modules within the FastAPI backend follows a strict internal layering pattern:
- **`router.py`**: FastAPI APIRouter defining HTTP endpoints, request/response dependency injection, authentication guards, and rate limiting/idempotency checks.
- **`schemas.py`**: Pydantic v2 models defining strict request payloads, response serialization, and query parameters.
- **`service.py`**: Pure business logic layer orchestrating domain rules, calculating scores, managing session states, and invoking external providers outside DB transactions.
- **`repository.py`**: Data access layer executing asynchronous SQLAlchemy queries against PostgreSQL.
- **`models.py`**: SQLAlchemy ORM table definitions linked to UUID resource IDs and stable topic/concept keys.

---

## 2. Component Dependency & Interaction Diagram (Mermaid)

```mermaid
graph TD
    subgraph FastAPI Router Layer
        R[router.py: HTTP Endpoints & Auth Guards]
    end

    subgraph Validation & Serialization Layer
        S[schemas.py: Pydantic v2 Models & Zod Validation Bridge]
    end

    subgraph Business Domain Layer
        SV[service.py: Domain Logic, Scoring, State Machine]
    end

    subgraph Data Access Layer
        REPO[repository.py: SQLAlchemy Async Queries]
        MODELS[models.py: PostgreSQL ORM Definitions]
    end

    subgraph External Provider Layer
        AI[Provider Module: Gemini / OpenAI Clients]
    end

    R -->|Validates Input| S
    R -->|Invokes Service| SV
    SV -->|Queries Data| REPO
    REPO -->|Executes on| MODELS
    SV -->|Calls AI Out-of-Transaction| AI
```

---

## 3. Key Component Responsibilities & Interfaces

### 3.1 Authentication Component (`auth`)
- **Responsibilities**: JWT token issuance, refresh cookie rotation with secure/httpOnly/samesite flags, CSRF token validation, CORS enforcement, and student ownership verification middleware.
- **Key Schemas**: `TokenResponse`, `LoginRequest`, `RefreshRequest`.

### 3.2 Knowledge Component (`knowledge`)
- **Responsibilities**: Manages hierarchical topics, concepts, stable concept keys (e.g., `topic:photosynthesis:light-reaction`), and versioned learning content.
- **Key Schemas**: `TopicResponse`, `ConceptDetail`, `ContentVersionManifest`.

### 3.3 Provider Component (`provider`)
- **Responsibilities**: Implements exact interface contracts for external AI vendors (`generate_structured`, `generate_text`, `health_check`, `embed_texts`, `transcribe`, `synthesize`). Ensures all calls are executed outside database transactions.
- **Key Schemas**: `AICompletionRequest`, `StructuredGenerationResponse`.

### 3.4 Assessment Component (`assessment`)
- **Responsibilities**: Evaluates student transcripts against expected concept rubrics. Computes deterministic metrics:
  - Coverage: `Wcorrect / Wtotal`
  - Accuracy: `Wcorrect / (Wcorrect + Wwrong)` (handles null denominators gracefully)
  - Uncertainty Weight: `uncertainty_weight` fraction of uncertain assertions.
- **Key Schemas**: `AssessmentEvaluationRequest`, `AssessmentResultResponse`.

### 3.5 Conversation & Speech Components (`conversation`, `speech`)
- **Responsibilities**: Manages interactive dialogue state, push-to-talk (PTT) state machine (`IDLE` to `COMPLETED`), Whisper transcription, and TTS synthesis.
- **Key Schemas**: `ConversationTurnRequest`, `AudioTranscriptionResponse`.

### 3.6 Graph & Visualization Components (`graph`, `challenges`, `review`)
- **Responsibilities**: Manages concept dependency graphs for `@xyflow/react`, generates targeted misconception challenges, and schedules spaced repetition reviews.
- **Key Schemas**: `GraphNodePayload`, `ChallengeItem`, `ReviewSchedule`.
