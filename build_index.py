import json
from pathlib import Path
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

chunks_path = Path("data/processed/chunks.json")
index_dir = Path("data/index")
index_dir.mkdir(parents=True, exist_ok=True)

chunks = json.loads(chunks_path.read_text(encoding="utf-8"))
texts = [chunk["text"] for chunk in chunks]

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(
    texts, batch_size=32, show_progress_bar=True, normalize_embeddings=True
)
embeddings = np.asarray(embeddings, dtype="float32")

dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)
index.add(embeddings)

faiss.write_index(index, str(index_dir / "chunks.index"))
(index_dir / "metadata.json").write_text(
    json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8"
)

print(f"Indexed {index.ntotal} chunks with dimension {dimension}.")