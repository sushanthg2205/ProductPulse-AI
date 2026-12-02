
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parents[2]

EMBEDDINGS_DIR = PROJECT_ROOT / "data" / "embeddings"


def semantic_search():

    print("Loading saved embeddings...")

    embeddings = np.load(
        EMBEDDINGS_DIR / "manual_embeddings.npy"
    )

    chunks = np.load(
        EMBEDDINGS_DIR / "manual_chunks.npy",
        allow_pickle=True
    )

    print("Loading embedding model...")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    question = input(
        "\nAsk a question about Samsung Galaxy S24: "
    )

    # Convert customer question into a vector
    query_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    # Calculate cosine similarity
    similarity_scores = np.dot(
        embeddings,
        query_embedding
    )

    # Find the most relevant chunk
    best_index = np.argmax(similarity_scores)

    best_score = similarity_scores[best_index]

    print("\nMost relevant information found!")

    print("Similarity score:", round(float(best_score), 4))

    print("\nRetrieved document content:\n")

    print(chunks[best_index])


if __name__ == "__main__":
    semantic_search()

