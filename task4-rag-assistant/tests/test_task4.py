"""Offline tests: fake embeddings and a fake LLM (no download or API key)."""
from types import SimpleNamespace

from chromadb import Documents, EmbeddingFunction, Embeddings

import ingest
import llm_handler
import retriever


class FakeEmbedding(EmbeddingFunction):
    def __init__(self):
        pass

    def __call__(self, input: Documents) -> Embeddings:
        return [[t.lower().count(w) + 0.01 for w in ("belt", "motor", "repair")] for t in input]


def test_chunks_keep_source():
    chunks = list(ingest.load_chunks())
    assert len({meta["source"] for _, _, meta in chunks}) == 5
    assert all(len(text) <= 300 for _, text, _ in chunks)


def test_store_and_retrieve(monkeypatch, tmp_path):
    monkeypatch.setattr(retriever, "DB_DIR", str(tmp_path))
    monkeypatch.setattr(retriever.embedding_functions, "DefaultEmbeddingFunction", FakeEmbedding)
    ingest.main()
    ingest.main()  # running twice must not duplicate chunks
    assert retriever.get_collection().count() == len(list(ingest.load_chunks()))
    assert len(retriever.retrieve("belt")) == 3


def test_context_reaches_llm(monkeypatch):
    sent = {}

    def create(**kwargs):
        sent.update(kwargs)
        message = SimpleNamespace(content="ok")
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    monkeypatch.setattr(llm_handler, "OpenAI", lambda **_: client)
    monkeypatch.setenv("LLM_API_KEY", "test")
    monkeypatch.setenv("LLM_MODEL", "test")
    llm_handler.answer("q?", [{"source": "a.txt", "text": "belt info"}])
    assert "belt info" in sent["messages"][1]["content"]
