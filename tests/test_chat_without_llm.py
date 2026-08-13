from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_chat_requires_mapping_for_known_intent_without_mapping() -> None:
    response = client.post(
        "/api/chat",
        json={"question": "Quel est le montant total des achats ?"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["requires_mapping"] is True
    assert payload["selected_tool"] == "total_purchase_amount"
    assert payload["source"] == "mapping_required"


def test_chat_returns_clear_message_when_excel_is_absent() -> None:
    response = client.post(
        "/api/chat",
        json={
            "question": "Quel est le montant total des achats ?",
            "mapping": {"total_amount": "Amount"},
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["requires_mapping"] is False
    assert payload["selected_tool"] == "total_purchase_amount"
    assert payload["source"] == "excel_not_available"
    assert "Le fichier Excel Achats n'est pas encore disponible." in payload["answer"]


def test_chat_does_not_crash_with_unknown_question() -> None:
    response = client.post(
        "/api/chat",
        json={"question": "Peux-tu expliquer la meteo de demain ?"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["confidence"] == "low"
    assert payload["selected_tool"] is None
    assert payload["requires_mapping"] is False
    assert "pas encore supportee" in payload["answer"]
