"""Run all sample complaints (including edge cases) and save the results."""
import json
from pathlib import Path

import database
from classifier import classify

SAMPLES = Path(__file__).parent / "samples"


def main():
    results = []
    for line in (SAMPLES / "inputs.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            record = classify(line.strip())
            results.append({"id": database.save(record), **record.model_dump()})
        except Exception as exc:  # keep going and record the failure
            results.append({"complaint": line, "error": str(exc)})
        print(json.dumps(results[-1]))
    (SAMPLES / "outputs.json").write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
