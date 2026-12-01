# AI Provider Architecture Specification

## 1. Provider Responsibility Matrix
Explain Back AI integrates two primary AI vendors with strict functional boundaries and clear fallback protocols:

| Provider | Permitted Capabilities | Prohibited Capabilities |
|----------|------------------------|-------------------------|
| **Google Gemini** (`gemini-2.5-pro`, `gemini-2.5-flash`) | Assessment evaluation, structured question generation, misconception analysis, practical challenge creation. | Speech-to-Text (STT), text-to-speech (TTS), vector embeddings. |
| **OpenAI** (`OPENAI_TEXT_MODEL`, `OPENAI_EMBEDDING_MODEL`, `OPENAI_TRANSCRIPTION_MODEL`, `OPENAI_TTS_MODEL`) | Selective verification, text fallback generation, vector embeddings, audio transcription (`OPENAI_TRANSCRIPTION_MODEL`), speech synthesis (`OPENAI_TTS_MODEL`). | Complex rubric assessment (handled by Gemini). |

---

## 2. Standardized Interface Signatures
All AI provider integrations adhere strictly to the following Python interface definitions in the `provider` module:

```python
from typing import Any, Dict, List, Optional, Type
from pydantic import BaseModel

class AIProviderInterface:
    async def generate_structured(
        self, 
        prompt: str, 
        response_schema: Type[BaseModel], 
        temperature: float = 0.2,
        prompt_version: str = "v1.2.0"
    ) -> BaseModel:
        """Generates a strictly validated Pydantic model response from the AI provider."""
        pass

    async def generate_text(
        self, 
        prompt: str, 
        system_prompt: Optional[str] = None,
        temperature: float = 0.7
    ) -> str:
        """Generates raw text response with optional system instructions."""
        pass

    async def health_check(self) -> Dict[str, Any]:
        """Returns API availability and latency metrics for the vendor."""
        pass

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """Generates vector embeddings for retrieval and semantic search."""
        pass

    async def model_metadata(self) -> Dict[str, str]:
        """Returns active model identifiers and pinned version metadata."""
        pass

    async def transcribe(self, audio_bytes: bytes, options: Optional[Dict[str, Any]] = None) -> str:
        """Transcribes audio using configured OpenAI transcription model (OPENAI_TRANSCRIPTION_MODEL)."""
        pass

    async def synthesize(self, text: str, options: Optional[Dict[str, Any]] = None) -> bytes:
        """Synthesizes speech audio from text using OpenAI TTS or browser fallback."""
        pass
```

---

## 3. Operational Guarantees
1. **Out-of-Transaction Execution**: AI provider network calls are invoked strictly outside SQLAlchemy transaction scopes. A database session is opened only to fetch inputs or persist final parsed outputs.
2. **Pinned Versioning**: Every session binds a specific `content_version` and `prompt_version` (e.g. `v1.2.0`), ensuring that prompt variations do not invalidate historical student assessments or introduce grading drift.
3. **Fallback & Graceful Degradation**: If Gemini primary assessment fails or times out, the system automatically falls back to OpenAI text models for secondary evaluation verification. If OpenAI TTS fails, the client seamlessly falls back to the browser's native Web Speech API synthesis.
