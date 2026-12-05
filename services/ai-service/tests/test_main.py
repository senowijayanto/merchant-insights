from collections.abc import AsyncIterator

from fastapi.testclient import TestClient

from ai_service.main import app, get_chat_model


class FakeChat:
    """Pengganti LLM sungguhan: test cepat, gratis, dan deterministik."""

    async def stream(self, question: str) -> AsyncIterator[str]:
        for token in ["Halo", ", ", question]:
            yield token


app.dependency_overrides[get_chat_model] = FakeChat
client = TestClient(app)


def test_healthz() -> None:
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_chat_streams_sse() -> None:
    resp = client.post("/v1/chat", json={"merchant_id": 1, "question": "menu terlaris?"})
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("text/event-stream")
    assert resp.text == ("data: Halo\n\ndata: , \n\ndata: menu terlaris?\n\ndata: [DONE]\n\n")


def test_chat_rejects_empty_question() -> None:
    resp = client.post("/v1/chat", json={"merchant_id": 1, "question": ""})
    assert resp.status_code == 422
