"""Offline tests: the LLM is faked, so no API key is needed."""
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

import classifier
import database
from models import Classification, ComplaintRecord

GOOD = '{"category": "Electrical", "priority": "High", "reason": "burning smell"}'


def fake_llm(monkeypatch, content):
    def create(**_):
        message = SimpleNamespace(content=content)
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])
    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    monkeypatch.setattr(classifier, "OpenAI", lambda **_: client)
    monkeypatch.setenv("LLM_API_KEY", "test")
    monkeypatch.setenv("LLM_MODEL", "test")


def test_valid_reply(monkeypatch):
    fake_llm(monkeypatch, GOOD)
    assert classifier.classify("Motor smells burnt").category == "Electrical"


def test_bad_reply_is_rejected(monkeypatch):
    fake_llm(monkeypatch, "not json")
    with pytest.raises(ValueError):
        classifier.classify("Motor smells burnt")


def test_unknown_priority_is_rejected():
    with pytest.raises(ValidationError):
        Classification(category="Sensor", priority="Urgent", reason="x")


def test_save_and_read(monkeypatch, tmp_path):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    database.save(ComplaintRecord(complaint="it's broken'; --", category="Unknown",
                                  priority="Low", reason="vague"))
    assert database.fetch_all()[0]["complaint"] == "it's broken'; --"
