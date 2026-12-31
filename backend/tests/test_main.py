import pytest
from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import main


@pytest.fixture
def client(monkeypatch):
    seen = {}

    def fake_llm(prompt_value):
        seen["prompt"] = prompt_value.to_string()
        return AIMessage(content="Use a multi-stage Dockerfile.")

    monkeypatch.setattr(main, "chain", main.prompt_template | RunnableLambda(fake_llm))
    c = TestClient(main.app)
    c.seen = seen
    return c


def test_health(client):
    assert client.get("/").status_code == 200


def test_generates_an_answer(client):
    res = client.post("/api/generate", json={"prompt": "Shrink my Docker image"})
    assert res.status_code == 200
    assert res.json() == {"response": "Use a multi-stage Dockerfile."}
    assert "Shrink my Docker image" in client.seen["prompt"]


@pytest.mark.parametrize("prompt", ["", "   ", "x" * 4001])
def test_rejects_blank_or_huge_prompts(client, prompt):
    assert client.post("/api/generate", json={"prompt": prompt}).status_code == 422


def test_model_failure_is_a_502_without_provider_text(client, monkeypatch):
    def boom(_):
        raise RuntimeError("quota exceeded for key AIza-secret")

    monkeypatch.setattr(main, "chain", main.prompt_template | RunnableLambda(boom))
    res = client.post("/api/generate", json={"prompt": "hi"})
    assert res.status_code == 502
    assert "AIza" not in res.text
