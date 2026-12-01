# Hosted embedding strategy
Use EmbeddingProvider.embed_texts(texts) and model_metadata(). Namespace key = provider + model identifier/revision + dimensions + normalization + content_version + preprocessing_version. Persist reference ID and source text hash with each vector. Never compare vectors from different namespaces, silently pad/truncate vectors or fallback between providers inside an index.

Phase 2 starts with small-corpus PostgreSQL rows containing vector payload metadata and CPU NumPy cosine search; pgvector is optional only after measured need and explicit migration. Embedding retrieval is candidate selection, not a proof of correctness or a contradiction detector. Pin dimensions from actual returned vectors and reject nonfinite/mismatched vectors. Normalize consistently; reject zero vectors. Stable sort ties by concept key.

Reindex: create new namespace, embed versioned content in bounded batches outside transactions, validate completeness/dimension/checksums, run retrieval fixtures, atomically activate manifest. Old sessions retain old index/content provenance. No querying partially built indexes. Backfill resumes by content hash with bounded cost reservations.

Cache only content embeddings initially. Student embeddings are personal data with retention/deletion rules; disable durable student embedding cache until consent and deletion tests exist. Similarity thresholds are tuned on training/development splits and frozen before evaluation, never called model probabilities.
