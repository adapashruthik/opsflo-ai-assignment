"""Ask every sample question and save question, chunks and answer."""
import json
from pathlib import Path

from llm_handler import answer
from retriever import retrieve

SAMPLES = Path(__file__).parent / "samples"


def main():
    results = []
    for question in (SAMPLES / "inputs.txt").read_text(encoding="utf-8").splitlines():
        if not question.strip():
            continue
        chunks = retrieve(question)
        try:
            reply = answer(question, chunks)
        except Exception as exc:
            reply = f"ERROR: {exc}"
        results.append({"question": question, "chunks": chunks, "answer": reply})
        print(f"Q: {question}\nA: {reply}\n")
    (SAMPLES / "outputs.json").write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
