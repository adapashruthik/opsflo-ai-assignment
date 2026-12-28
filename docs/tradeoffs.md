# Trade-offs
- LLM classification handles varied wording better than keywords, but costs money or quota and can be wrong.
- SQLite needs no server, but is not suited to many concurrent writers.
- Local embeddings are free and private, but weaker than some larger models.
- Plain Python with few libraries is easier to explain than a full agent framework.
- Grounding relies on the prompt, which reduces but does not eliminate hallucination.
