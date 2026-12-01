# Provider routing policy
| Task | Primary | Fallback / verifier |
|---|---|---|
| Concept assessment, misconception evaluation | Configured PRIMARY_LLM_PROVIDER (default gemini) | Configured secondary (default openai) |
| Adaptive question generation | Primary (default Gemini) | Other configured text provider |
| Practical reasoning evaluation | Primary (default Gemini) | Selective OpenAI verification |
| Secondary verification | OpenAI by default | Uncertain result if unavailable; no infinite provider loop |
| Speech transcription | OpenAI | Re-record or TEXT/HYBRID, not assumed Gemini audio compatibility |
| Speech synthesis | OpenAI | Browser Speech Synthesis with visible text |
| Embeddings | OpenAI by default | No transparent model fallback; create new namespace and reindex |

Run one primary call normally. Trigger verification only for proposed contradictions, internally conflicting evidence, high-confidence student/low-evidence mismatch or a configured audit sample. Set `requires_verification` before dispatch. Final unresolved conflict becomes uncertain, never majority-vote confidence. Track primary, verifier and fallback attempt records separately; result provider/model names the final classifier, request records preserve lineage.

Retries: 429/timeout/transient 5xx only, bounded exponential backoff with jitter and Retry-After within global deadline. No retry on credentials/unsupported model/schema incompatibility without corrected configuration. Never send private content to another provider without disclosure/consent. Browser synthesis may use OS/cloud voices: disclose browser-vendor behavior, no promise it is offline.
