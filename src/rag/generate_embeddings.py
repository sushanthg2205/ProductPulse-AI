
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHUNKS_DIR = PROJECT_ROOT / "data" / "chunks"
OUTPUT_DIR = PROJECT_ROOT / "data" / "embeddings"


def generate_embeddings():

    print("Loading embedding model...")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    chunk_files = sorted(
        CHUNKS_DIR.glob("chunk_*.txt"),
        key=lambda path: int(path.stem.split("_")[1])
    )

    if not chunk_files:
        raise FileNotFoundError("No chunk files found!")

    texts = [
        file.read_text(encoding="utf-8")
        for file in chunk_files
    ]

    print("Generating embeddings...")

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Save numerical vectors
    np.save(
        OUTPUT_DIR / "manual_embeddings.npy",
        embeddings
    )

    # Save corresponding document chunks
    np.save(
        OUTPUT_DIR / "manual_chunks.npy",
        np.array(texts, dtype=object)
    )

    print("\nEmbeddings saved successfully!")

    print("Total chunks:", len(texts))
    print("Embedding shape:", embeddings.shape)

    print(
        "Embedding file:",
        OUTPUT_DIR / "manual_embeddings.npy"
    )

    print(
        "Chunk file:",
        OUTPUT_DIR / "manual_chunks.npy"
    )


if __name__ == "__main__":
    generate_embeddings()

