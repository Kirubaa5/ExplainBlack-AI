# Voice Experience & Interaction Specification

## 1. Voice Interaction Design Principles
Explain Back AI provides a reliable, turn-based Push-To-Talk (PTT) voice interface that mirrors natural conversational study sessions without full-duplex streaming complexity.

---

## 2. Voice Experience Component Guidelines
- **Push-To-Talk Mechanics**: The student holds down a prominent PTT button (or spacebar hotkey) to record audio (`RECORDING` state) and releases to submit (`UPLOADING` state). Enforces `MAX_AUDIO_DURATION_SECONDS` (default 180s) timer. No open-microphone duplex claims are made.
- **Visual State Feedback**: Clear status indicators display the current voice FSM state (`READY_TO_RECORD`, `RECORDING`, `UPLOADING`, `TRANSCRIBING`, `TRANSCRIPT_REVIEW`, `EVALUATING`, `AI_SPEAKING`).
- **Voice-Text Hybrid**: Students can fluidly transition between speaking and typing at any point during a session.
- **Transcript Review Controls**: Supports review approval, review skip, re-record (discarding current buffer to return to `READY_TO_RECORD`), and quick inline editing where typing is never mandatory.
- **Empty Audio & Error Handling**: Automatically handles empty audio (< 0.5s) returning to `READY_TO_RECORD`, and allows retrying the exact failed step upon network or transcription errors without restarting the session.
- **Synthesized Audio & Fallback**: AI responses are synthesized via configured OpenAI TTS model (`OPENAI_TTS_MODEL`). If network or API errors occur, the UI gracefully falls back to the browser's native Web Speech API synthesis (`window.speechSynthesis`).
- **Media Cleanup**: Explicitly stops all media tracks (`mediaStream.getTracks().forEach(t => t.stop())`) upon session completion, cancellation, or unmount.
