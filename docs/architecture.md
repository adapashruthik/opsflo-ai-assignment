# Architecture

```mermaid
flowchart LR
  A[Complaint] --> B[LLM classifier] --> C[Pydantic check] --> D[(SQLite)] --> E[JSON output]
```

```mermaid
flowchart LR
  F[Documents] --> G[Chunks] --> H[Embeddings] --> I[(ChromaDB)]
  Q[Question] --> I --> J[Top 3 chunks] --> K[LLM] --> L[Answer and log]
```
