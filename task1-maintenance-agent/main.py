import json
from pathlib import Path

import database
from classifier import classify

SAMPLES = Path(__file__).parent / "samples" / "outputs.jsonl"


def main():
    print("Enter a complaint, 'list' to see records, or 'exit'.")
    while True:
        text = input("\nComplaint: ").strip()
        if text.lower() == "exit":
            break
        if text.lower() == "list":
            print(json.dumps(database.fetch_all(), indent=2))
            continue
        if not text:
            print("Please enter a complaint.")
            continue
        try:
            record = classify(text)
            record_id = database.save(record)
        except Exception as exc:
            print(f"Error: {exc}")
            continue
        output = {"id": record_id, **record.model_dump()}
        print(json.dumps(output, indent=2))
        SAMPLES.parent.mkdir(exist_ok=True)
        with SAMPLES.open("a", encoding="utf-8") as f:
            f.write(json.dumps(output) + "\n")


if __name__ == "__main__":
    main()
