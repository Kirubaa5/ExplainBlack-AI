# Baseline Models

Date: 2026-12-01

## 1. Approved Baselines
In accordance with system specifications, foundation models are restricted to hosted OpenAI and Gemini endpoints, alongside lightweight CPU Scikit-learn baselines. No local foundation model training or heavy GPU training is performed.

1. **TF-IDF + Logistic Regression (CPU):** Lightweight Scikit-learn baseline using TF-IDF feature extraction over student explanations combined with regularized logistic regression for classification.
2. **Hosted Embeddings Baseline:** Vector similarity matching against reference explanations using hosted embedding endpoints.
3. **Gemini Structured Output Baseline:** Primary LLM assessment using structured JSON generation.
4. **OpenAI Structured Output Baseline:** Selective verification LLM assessment using structured Pydantic parsing (`client.beta.chat.completions.parse`).
5. **Evidence-Validated Hybrid Pipeline:** Combining embedding similarity retrieval with structured LLM classification and literal evidence span verification.
