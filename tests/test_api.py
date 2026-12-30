from app.main import app
from app.schemas import NoteAnalysis
from app.services.gemini import GeminiServiceError
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch



client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_analyze_note_not_empty():
    response = client.post("/analyze-note", json={"note": ""})
    assert response.status_code == 422


def test_analyze_note_success():
    fake_result = NoteAnalysis(
        summary="Finish the backend API.",
        topics=["Backend", "API"],
        action_items=["Complete the backend API"],
        sentiment="neutral",
    )

    with patch("app.main.analyze_note", new=AsyncMock(return_value=fake_result)):
        response = client.post("/analyze-note", json={"note": "Finish the backend API."})

    assert response.status_code == 200
    data = response.json()
    assert "summary" in data
    assert "topics" in data
    assert "action_items" in data
    assert "sentiment" in data


def test_gemini_failure():
    with patch(
        "app.main.analyze_note",
        new=AsyncMock(side_effect=GeminiServiceError("Gemini unavailable"))
    ):
        response = client.post(
            "/analyze-note",
            json={"note": "Complete the backend API."}
        )

    assert response.status_code == 503