import json
from datetime import datetime, timezone
from pathlib import Path

from llm_handler import answer
from retriever import get_collection, retrieve

LOG = Path(__file__).parent / "logs" / "retrieval_logs.jsonl"


def main():
    if get_collection().count() == 0:
        print("The vector database is empty. Run: python ingest.py")
        return
    print("Ask a question, or type 'exit'.")
    while True:
        question = input("\nQuestion: ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue
        chunks = retrieve(question)
        print("\nRetrieved chunks:")
        for c in chunks:
            print(f"- {c['source']} (similarity {c['similarity']})\n  {c['text']}")
        try:
            reply = answer(question, chunks)
        except Exception as exc:
            print(f"Error: {exc}")
            continue
        print(f"\nAnswer: {reply}")
        LOG.parent.mkdir(exist_ok=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps({
                "time": datetime.now(timezone.utc).isoformat(),
                "question": question, "chunks": chunks, "answer": reply}) + "\n")


if __name__ == "__main__":
    main()
