from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_chat_endpoint_returns_temporary_answer() -> None:
    response = client.post("/api/chat", json={"question": "Le backend fonctionne ?"})

    assert response.status_code == 200
    payload = response.json()
    assert payload["backend_status"] == "operational"
    assert payload["data_status"] == "waiting_for_excel_file"
    assert "integration Excel" in payload["answer"]


def test_chat_endpoint_validates_empty_question() -> None:
    response = client.post("/api/chat", json={"question": ""})

    assert response.status_code == 422
