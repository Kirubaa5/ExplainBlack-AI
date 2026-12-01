# Failure Handling & Resilience Specification

## 1. Resilience Philosophy & Non-Blocking Design
Explain Back AI operates without Redis or Celery queue infrastructure. Fault tolerance, background task recovery, and resilience are engineered directly into FastAPI middleware and PostgreSQL database states.

---

## 2. Failure Modes & Recovery Strategies

### 2.1 AI Provider Timeouts & Vendor Outages
- **Scenario**: Google Gemini API times out (>30s) during assessment evaluation.
- **Handling**: Circuit breaker detects consecutive failures and automatically falls back to OpenAI text models for secondary evaluation verification.
- **User Impact**: Zero downtime; evaluation proceeds with fallback model while logging vendor latency metrics in the `usage` module.

### 2.2 Asynchronous Operation Failures & DB Lease Recovery
- **Scenario**: Background assessment or challenge generation job crashes midway due to worker restart or network partition.
- **Handling**: Long-running operations are tracked in PostgreSQL with `db_lease_expires_at` timestamps. A lightweight FastAPI background poller claims expired leases (`UPDATE operations SET status = 'recovering' WHERE db_lease_expires_at < NOW()`) and safely retries or marks tasks as `RECOVERABLE_ERROR`.

### 2.3 Database Transaction Isolation & AI Separation
- **Scenario**: Long-running AI generation call locks active database connection pool.
- **Handling**: Strict architectural rule: AI provider network calls execute **outside** active database transaction blocks. DB sessions are strictly opened to fetch input data, closed during AI inference, and re-opened to persist results.

### 2.4 Voice & Transcription Dropouts
- **Scenario**: Whisper audio upload fails mid-stream or transcription exceeds timeout.
- **Handling**: Client transitions to `RECOVERABLE_ERROR` state. The student is presented with a "Retry Upload" button or can instantly switch to text input mode without losing session context.
