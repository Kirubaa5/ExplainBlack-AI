# Voice Acceptance Report — ExplainBack AI

## Voice Interface Verification
- **STT Provider**: OpenAI Whisper via `SpeechService`.
- **TTS Provider**: OpenAI Audio Speech via `SpeechService`.
- **State Machine**: Zustand voice store (`IDLE`, `AI_SPEAKING`, `READY_TO_RECORD`, `RECORDING`, `TRANSCRIBING`, `EVALUATING`, `COMPLETED`).
- **Hardware Integration**: Web Audio API `AnalyserNode` configured for real-time microphone level monitoring.
- **Modes**: Voice Mode, Text Mode, and Hybrid Mode fully supported with shared session continuity.
