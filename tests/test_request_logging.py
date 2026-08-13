import logging

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint_still_works_with_request_logging(caplog) -> None:
    with caplog.at_level(logging.INFO):
        response = client.get("/api/health")

    assert response.status_code == 200
    assert any("request_completed" in record.message for record in caplog.records)


def test_chat_endpoint_still_works_with_request_logging() -> None:
    response = client.post("/api/chat", json={"question": "Le backend fonctionne ?"})

    assert response.status_code == 200
    assert response.json()["backend_status"] == "operational"
