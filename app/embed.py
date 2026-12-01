import requests
import numpy as np

EMBED_URL = "http://localhost:11434/api/embed"
EMBED_MODEL = "nomic-embed-text"

def embed(texts):
    """Turn a list of strings into a 2D array: one row of numbers per string."""
    response = requests.post(EMBED_URL, json={"model": EMBED_MODEL, "input": texts}, timeout=120)
    response.raise_for_status()
    return np.array(response.json()["embeddings"])

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

if __name__ == "__main__":
    sentences = [
        "The model runs 5 times faster than the baseline.",
        "Our approach achieves a 5x speedup.",
        "Inference latency was reduced significantly.",
        "The recipe needs two cups of flour.",
        "The model runs 5 times slower than the baseline.",
    ]
    vectors = embed(sentences)
    print("shape:", vectors.shape)          # (number of sentences, numbers per embedding)
    for i in range(1, len(sentences)):
        print(f"sentence 0 vs {i}: {cosine_similarity(vectors[0], vectors[i]):.3f}")