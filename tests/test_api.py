
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


from unittest.mock import patch

@patch("app.routes.hr.CosmosService")
@patch("app.routes.hr.FoundryService")
def test_ask_hr(mock_foundry_service, mock_cosmos_service):
    foundry_instance = mock_foundry_service.return_value
    cosmos_instance = mock_cosmos_service.return_value

    foundry_instance.get_conversation_id.return_value = "conv_test123"

    foundry_instance.ask_with_history.return_value = {
        "answer": "You get 20 annual paid leaves.",
        "conversation_id": "conv_test123",
    }

    response = client.post(
        "/api/hr/ask",
        json={
            "question": "How many annual leaves do I get?",
            "employee_id": "EMP001",
        },
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "You get 20 annual paid leaves."
    assert response.json()["conversation_id"] == "conv_test123"

    cosmos_instance.save_conversation.assert_called_once()

def test_empty_question():
    response = client.post(
        "/api/hr/ask",
        json={"question": ""},
    )

    assert response.status_code == 422
