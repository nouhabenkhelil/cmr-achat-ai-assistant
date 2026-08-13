from pathlib import Path

import pandas as pd
from fastapi.testclient import TestClient

from app.api.routes.tool_execution import get_purchase_repository
from app.main import app
from app.repositories.purchase_repository import PurchaseRepository


client = TestClient(app)


class InMemoryPurchaseRepository:
    def __init__(self, dataframe: pd.DataFrame) -> None:
        self._dataframe = dataframe

    def load_normalized_purchase_dataframe(
        self,
        mapping: dict[str, str],
        sheet_name: str | None = None,
    ) -> pd.DataFrame:
        return self._dataframe.copy()


def test_tool_execution_endpoint_exists() -> None:
    app.dependency_overrides[get_purchase_repository] = lambda: InMemoryPurchaseRepository(
        pd.DataFrame({"total_amount": [100]})
    )

    try:
        response = client.post(
            "/api/purchases/tools/execute",
            json={
                "tool_name": "total_purchase_amount",
                "mapping": {"total_amount": "Amount"},
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["success"] is True


def test_tool_execution_returns_controlled_error_when_mapping_missing() -> None:
    response = client.post(
        "/api/purchases/tools/execute",
        json={"tool_name": "total_purchase_amount"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is False
    assert payload["source"] == "mapping_required"
    assert "mapping" in payload["error"]


def test_tool_execution_returns_controlled_error_when_excel_is_absent(tmp_path: Path) -> None:
    missing_file = tmp_path / "future_source.xlsx"
    app.dependency_overrides[get_purchase_repository] = lambda: PurchaseRepository(
        excel_file_path=missing_file
    )

    try:
        response = client.post(
            "/api/purchases/tools/execute",
            json={
                "tool_name": "total_purchase_amount",
                "mapping": {"total_amount": "Amount"},
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is False
    assert payload["source"] == "excel_not_available"
    assert payload["error"] == "Le fichier Excel Achats n'est pas encore disponible."


def test_tool_execution_returns_controlled_error_when_tool_is_unknown() -> None:
    app.dependency_overrides[get_purchase_repository] = lambda: InMemoryPurchaseRepository(
        pd.DataFrame({"total_amount": [100]})
    )

    try:
        response = client.post(
            "/api/purchases/tools/execute",
            json={
                "tool_name": "unknown_tool",
                "mapping": {"total_amount": "Amount"},
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is False
    assert payload["source"] == "unsupported_tool"
    assert "non supporte" in payload["error"]


def test_tool_execution_does_not_create_excel_file_in_data_raw() -> None:
    before = set(Path("data/raw").glob("*.xls*"))

    response = client.post(
        "/api/purchases/tools/execute",
        json={
            "tool_name": "total_purchase_amount",
            "mapping": {"total_amount": "Amount"},
        },
    )

    after = set(Path("data/raw").glob("*.xls*"))
    assert response.status_code == 200
    assert after == before
