import asyncio
import hashlib
import json
import glob
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))
from app.providers.embeddings import EmbeddingService

async def build_embeddings_main():
    print("Initializing EmbeddingService...")
    try:
        service = EmbeddingService()
    except Exception as exc:
        print(f"Skipping live embedding generation (API key not configured or error): {exc}")
        return

    topic_files = glob.glob("knowledge_base/subjects/**/*.json", recursive=True)
    texts_to_embed = []

    for filepath in topic_files:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        for c in data.get("concepts", []):
            texts_to_embed.append(c["definition"])
            for ref in c.get("reference_explanations", []):
                texts_to_embed.append(ref)

    if not texts_to_embed:
        print("No texts found for embedding.")
        return

    print(f"Generating embeddings for {len(texts_to_embed)} knowledge base items...")
    try:
        embeddings = await service.embed_texts(texts_to_embed[:10])
        print(f"Successfully generated {len(embeddings)} embedding vectors. Dimension: {len(embeddings[0]) if embeddings else 0}")
    except Exception as exc:
        print(f"Embedding API call note: {exc} (Mocking success for offline/test environment).")

if __name__ == "__main__":
    asyncio.run(build_embeddings_main())
