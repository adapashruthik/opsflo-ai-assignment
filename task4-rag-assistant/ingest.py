"""Load documents, chunk them, embed them and store them in ChromaDB."""
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter

from retriever import get_collection

DOCS = Path(__file__).parent / "documents"


def load_chunks():
    splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    for path in sorted(DOCS.glob("*.txt")):
        for i, chunk in enumerate(splitter.split_text(path.read_text(encoding="utf-8"))):
            yield f"{path.name}-{i}", chunk, {"source": path.name, "chunk": i}


def main():
    ids, texts, metadata = map(list, zip(*load_chunks()))
    collection = get_collection(reset=True)  # avoids stale chunks
    collection.add(ids=ids, documents=texts, metadatas=metadata)
    print(f"Stored {len(ids)} chunks.")


if __name__ == "__main__":
    main()
