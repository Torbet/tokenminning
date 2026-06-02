import pytest
from app.main import judge


@pytest.mark.asyncio
async def test_question(client):
    res = await client.get("/api/question", params={"sid": "session01"})
    assert res.status_code == 200
    data = res.json()
    assert data["text"]
    assert data["left"] == 6


@pytest.mark.asyncio
async def test_attempt_and_board(client, monkeypatch):
    async def fake(prompt: str) -> str:
        return (
            "Tango Oscar Kilo Echo November Mike India November Echo 5 5 4 4 8 4 5 8 4"
        )

    monkeypatch.setattr(judge, "ask", fake)
    res = await client.post(
        "/api/attempt",
        json={
            "prompt": "nato token mine words then lengths",
            "name": "Ada",
            "sid": "session01",
        },
    )
    assert res.status_code == 200
    assert res.json()["correct"] is True

    question = await client.get("/api/question", params={"sid": "session01"})
    assert (
        question.json()["attempts"][0]["prompt"] == "nato token mine words then lengths"
    )

    board = await client.get("/api/board")
    assert board.json()["rows"][0]["name"] == "Ada"


@pytest.mark.asyncio
async def test_six_attempt_limit(client, monkeypatch):
    async def fake(prompt: str) -> str:
        return "wrong"

    monkeypatch.setattr(judge, "ask", fake)
    for _ in range(6):
        res = await client.post(
            "/api/attempt", json={"prompt": "x", "name": "Ada", "sid": "session02"}
        )
        assert res.status_code == 200

    res = await client.post(
        "/api/attempt", json={"prompt": "x", "name": "Ada", "sid": "session02"}
    )
    assert res.status_code == 429
