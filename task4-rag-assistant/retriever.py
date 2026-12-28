"""ChromaDB access. Embeddings use its built-in local all-MiniLM-L6-v2 model."""
from pathlib import Path

import chromadb
from chromadb.utils import embedding_functions

DB_DIR = str(Path(__file__).parent / "vector_db")
NAME = "maintenance_documents"


def get_collection(reset: bool = False):
    client = chromadb.PersistentClient(path=DB_DIR)
    embed = embedding_functions.DefaultEmbeddingFunction()
    options = {"name": NAME, "embedding_function": embed,
               "metadata": {"hnsw:space": "cosine"}}
    collection = client.get_or_create_collection(**options)
    if reset:
        client.delete_collection(NAME)
        collection = client.create_collection(**options)
    return collection


def retrieve(question: str, k: int = 3) -> list[dict]:
    result = get_collection().query(query_texts=[question], n_results=k)
    return [
        {"text": text, "source": meta["source"], "similarity": round(1 - dist, 3)}
        for text, meta, dist in zip(
            result["documents"][0], result["metadatas"][0], result["distances"][0])
    ]
