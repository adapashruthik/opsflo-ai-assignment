# Task 1: Intelligent Maintenance Agent

Flow: complaint → LLM classification and priority → Pydantic validation → SQLite → JSON.

Run: `python main.py` (type `list` to view stored records, `exit` to quit).

Sample inputs are in `samples/inputs.txt`. Each successful run appends to `samples/outputs.jsonl`.

Invalid model output is retried once, then rejected and not stored.

## Sample outputs and tests

- `python run_samples.py` saves real results to `samples/outputs.json`.
- `pytest` runs offline tests (no API key needed).
