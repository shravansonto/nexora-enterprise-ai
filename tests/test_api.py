
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


@patch("app.routes.hr.FoundryService")
def test_ask_hr(mock_service):
    mock_instance = mock_service.return_value

    mock_instance.ask_with_history.return_value = {
        "answer": "You get 20 annual paid leaves.",
        "conversation_id": "conv_test123",
    }

    response = client.post(
        "/api/hr/ask",
        json={"question": "How many annual leaves do I get?"},
    )

    assert response.status_code == 200
    assert response.json()["conversation_id"] == "conv_test123"
    assert "20 annual paid leaves" in response.json()["answer"]


def test_empty_question():
    response = client.post(
        "/api/hr/ask",
        json={"question": ""},
    )

    assert response.status_code == 422
