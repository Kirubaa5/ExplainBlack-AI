# Voice Architecture Specification

## 1. Voice State Machine & Allowed Transitions
The voice interaction pipeline operates on a deterministic finite state machine (FSM) enforcing reliable Push-To-Talk (PTT) semantics without full duplex claims. 

### 1.1 Complete Voice State Definitions
1. **`IDLE`**: Initial state; microphone uninitialized or dormant.
2. **`STARTING`**: Requesting browser microphone permissions and initializing Web Audio API media streams (`navigator.mediaDevices.getUserMedia`).
3. **`AI_SPEAKING`**: AI voice output is actively playing via `OPENAI_TTS_MODEL` or browser speech synthesis fallback. PTT input is disabled.
4. **`READY_TO_RECORD`**: Microphone active, waiting for student PTT trigger.
5. **`RECORDING`**: Student is holding PTT button; audio stream is capturing locally. Enforces `MAX_AUDIO_DURATION_SECONDS` timer (default 180s) to auto-stop recording if exceeded.
6. **`UPLOADING`**: Audio chunk/blob is transmitting to the backend transcription endpoint. Validates against `MAX_AUDIO_UPLOAD_MB`. If audio is empty or below minimum duration threshold, transitions back to `READY_TO_RECORD` with validation error.
7. **`TRANSCRIBING`**: Backend is executing transcription using `OPENAI_TRANSCRIPTION_MODEL`.
8. **`TRANSCRIPT_REVIEW`**: Transcript rendered for student review. Supports review skip, re-record (discarding current buffer and returning to `READY_TO_RECORD`), and quick approval where typing is never mandatory (one-click approval).
9. **`EVALUATING`**: Backend evaluates approved transcript against concept rubric using Gemini primary assessment.
10. **`PREPARING_QUESTION`**: Generating follow-up probing question or misconception challenge.
11. **`COMPLETED`**: Turn session successfully finalized. Media tracks stopped (`mediaStream.getTracks().forEach(t => t.stop())`).
12. **`RECOVERABLE_ERROR`**: Transient failure encountered (network drop, transcription timeout). Allows retry of the **actual failed step** (e.g. retrying upload or retry transcribing without restarting the session), cancellation, or reset to `IDLE`.

---

## 2. State Transition Table

| Current State | Trigger / Event | Target State | Error / Fallback State |
|---------------|-----------------|--------------|------------------------|
| `IDLE` | User clicks "Start Voice Session" | `STARTING` | `RECOVERABLE_ERROR` |
| `STARTING` | Permission granted & stream ready | `READY_TO_RECORD` | `RECOVERABLE_ERROR` |
| `READY_TO_RECORD` | AI starts speaking / TTS playback | `AI_SPEAKING` | `RECOVERABLE_ERROR` |
| `AI_SPEAKING` | TTS playback finished | `READY_TO_RECORD` | `RECOVERABLE_ERROR` |
| `READY_TO_RECORD` | Student presses PTT (MouseDown/TouchStart) | `RECORDING` | `RECOVERABLE_ERROR` |
| `RECORDING` | Student releases PTT / Max duration reached | `UPLOADING` | `RECOVERABLE_ERROR` |
| `UPLOADING` | Upload complete (HTTP 200 OK) | `TRANSCRIBING` | `RECOVERABLE_ERROR` |
| `UPLOADING` | Empty audio detected (< 0.5s or 0 bytes) | `READY_TO_RECORD` | `READY_TO_RECORD` |
| `TRANSCRIBING` | Transcription received successfully | `TRANSCRIPT_REVIEW` | `RECOVERABLE_ERROR` |
| `TRANSCRIPT_REVIEW` | Student clicks "Approve" or "Skip Review" | `EVALUATING` | `RECOVERABLE_ERROR` |
| `TRANSCRIPT_REVIEW` | Student clicks "Re-Record" | `READY_TO_RECORD` | `READY_TO_RECORD` |
| `EVALUATING` | Gemini assessment evaluation complete | `PREPARING_QUESTION` | `RECOVERABLE_ERROR` |
| `PREPARING_QUESTION` | Next question prepared | `AI_SPEAKING` (or `COMPLETED`) | `RECOVERABLE_ERROR` |
| `RECOVERABLE_ERROR` | User clicks "Retry Failed Step" | Retries current active step | `IDLE` |
| Any State | User clicks "Cancel" / Stops session | `COMPLETED` (stops tracks) | `IDLE` |

---

## 3. Voice State Machine Diagram (Mermaid)

```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> STARTING: Start Voice Session
    STARTING --> READY_TO_RECORD: Permissions Granted
    READY_TO_RECORD --> AI_SPEAKING: AI Speaks
    AI_SPEAKING --> READY_TO_RECORD: TTS Finished
    READY_TO_RECORD --> RECORDING: Press PTT
    RECORDING --> UPLOADING: Release PTT / Max Duration
    UPLOADING --> TRANSCRIBING: Upload Success (200 OK)
    UPLOADING --> READY_TO_RECORD: Empty Audio / Invalid
    TRANSCRIBING --> TRANSCRIPT_REVIEW: STT Ready
    TRANSCRIPT_REVIEW --> EVALUATING: Approve / Skip Review
    TRANSCRIPT_REVIEW --> READY_TO_RECORD: Re-Record
    EVALUATING --> PREPARING_QUESTION: Evaluation Done
    PREPARING_QUESTION --> AI_SPEAKING: Next Question
    PREPARING_QUESTION --> COMPLETED: Session End
    
    state ErrorHandling {
        RECOVERABLE_ERROR --> UPLOADING: Retry Failed Step
        RECOVERABLE_ERROR --> IDLE: Cancel / Reset
    }
    
    STARTING --> RECOVERABLE_ERROR: Permission Denied
    TRANSCRIBING --> RECOVERABLE_ERROR: Timeout
    UPLOADING --> RECOVERABLE_ERROR: Network Error
```

---

## 4. Privacy, Retention & Hybrid Interaction Guarantees
- **Audio Retention**: `AUDIO_RETENTION_ENABLED=false`. Raw audio files are processed in-memory or stored temporarily and deleted immediately upon transcription completion.
- **Max Upload & Duration**: Constrained by `MAX_AUDIO_UPLOAD_MB` (default 10MB) and `MAX_AUDIO_DURATION_SECONDS` (default 180s).
- **Voice-Text Hybrid**: Students can fluidly switch between voice (PTT) and text input at any turn. Typing is never mandatory during `TRANSCRIPT_REVIEW`.
- **Media Cleanup**: When sessions complete or cancel, all active media tracks are explicitly stopped (`mediaStream.getTracks().forEach(t => t.stop())`).
