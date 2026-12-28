# Task 4: Retrieval-Based AI Assistant

Flow: documents → chunks → embeddings → ChromaDB → top 3 chunks → LLM answer.

Run `python ingest.py` once (and after editing documents), then `python main.py`.
The first run downloads the embedding model, so it needs internet.

Chunk size is 300 characters with 50 overlap, because the documents are short.
Questions are in `samples/inputs.txt`; results are logged to `logs/retrieval_logs.jsonl`.

The documents are self-created samples, not real equipment manuals.

## Sample outputs and tests

- `python run_samples.py` saves real results to `samples/outputs.json`.
- `pytest` runs offline tests (no API key needed).
