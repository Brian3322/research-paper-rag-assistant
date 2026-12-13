import json
from pathlib import Path
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

index_dir = Path("data/index")
index = faiss.read_index(str(index_dir / "chunks.index"))
metadata = json.loads((index_dir / "metadata.json").read_text(encoding="utf-8"))

model = SentenceTransformer("all-MiniLM-L6-v2")


def search(query: str, top_k: int = 5):
  q_emb = model.encode([query], normalize_embeddings=True)
  q_emb = np.asarray(q_emb, dtype="float32")
  scores, indices = index.search(q_emb, top_k)

  results = []
  for score, idx in zip(scores[0], indices[0]):
    if idx == -1:
      continue
    item = metadata[idx]
    results.append({
        "score": float(score),
        "chunk_id": item["chunk_id"],
        "doc_id": item["doc_id"],
        "doc_title": item["doc_title"],
        "page_number": item["page_number"],
        "text": item["text"],
    })
  return results


if __name__ == "__main__":
  test_query = "How is RAG evaluated and what metrics measure faithfulness?"
  hits = search(test_query, top_k=3)
  for rank, h in enumerate(hits, start=1):
    print(f"--- Result {rank} (score: {h['score']:.3f}) ---")
    print(
        f"Source: {h['doc_id']} ({h['doc_title']}) | Page {h['page_number']} |"
        f" {h['chunk_id']}"
    )
    print(h["text"][:300], "...\n")