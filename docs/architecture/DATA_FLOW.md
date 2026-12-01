# Data Flow Architecture Specification

## 1. Overview of Data Lifecycles
The system handles student learning data through tightly controlled execution pipelines. All operations involving external AI providers are executed strictly **outside** active database transactions to prevent connection pool exhaustion and locking issues. Long-running evaluation tasks use asynchronous operation polling backed by database lease recovery mechanisms without queue infrastructure.

---

## 2. Core Data Flow Diagram (Mermaid)

```mermaid
sequenceDiagram
    participant Client as React SPA Client
    participant API as FastAPI Router
    participant DB as PostgreSQL DB
    participant AI as AI Provider Module
    participant Vendor as Gemini / OpenAI API

    Note over Client, Vendor: Pipeline: Student Explanation & Assessment
    
    Client->>API: POST /api/v1/assessments (Audio blob or Text transcript)
    API->>DB: Fetch pinned content & prompt version (Read transaction)
    DB-->>API: Version manifest & concept rubric
    
    Note over API: Release DB connection before AI call
    
    API->>AI: generate_structured(transcript, rubric, prompt_version)
    AI->>Vendor: API Request (Gemini / OpenAI)
    Vendor-->>AI: Raw JSON response
    AI-->>API: Validated structured evaluation object
    
    API->>DB: Begin write transaction: Save assessment score & evidence
    DB-->>API: Commit success (UUID resource ID generated)
    API-->>Client: HTTP 201 Created (Assessment Result & Deterministic Scores)
```

---

## 3. Specialized Data Flows

### 3.1 Speech-to-Text & Transcription Flow
1. Client records audio via Push-To-Talk (PTT) in `RECORDING` state.
2. Client uploads audio blob (`UPLOADING` state).
3. Backend receives audio file in `speech` module, validates size (`MAX_AUDIO_UPLOAD_SIZE_MB = 25`), and invokes OpenAI Whisper `transcribe(audio, options)` outside DB transaction.
4. Transcript returned with typed substring evidence (`TRANSCRIPT_REVIEW` state).
5. Audio is immediately discarded (`privacy_retention_audio = false`), meeting temporary cleanup requirements.

### 3.2 Asynchronous Operation Polling with DB Lease Recovery
1. For intensive assessment or challenge generation requests, the API creates a pending job record in PostgreSQL with a leasing timestamp (`db_lease_expires_at`).
2. The client receives an operation poll URL (`GET /api/v1/operations/{op_id}`).
3. Background tasks or request re-entrant checks claim expired leases from the database table to resume processing without Redis or Celery queues.
4. Upon completion, results are committed to the DB and status transitions to `COMPLETED`.

### 3.3 Analytics & Progress Aggregation Flow
1. Student telemetry and assessment scores are recorded per session.
2. Analytics module queries historical score data across stable concept keys.
3. Recharts renders coverage and accuracy trends over time.
