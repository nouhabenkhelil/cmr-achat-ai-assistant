from pathlib import Path

import pandas as pd
from fastapi.testclient import TestClient

from app.api.routes.purchase_data import get_purchase_repository
from app.main import app
from app.repositories.purchase_repository import PurchaseRepository


client = TestClient(app)


def test_purchase_data_profile_returns_missing_status(tmp_path: Path) -> None:
    missing_file = tmp_path / "future_source.xlsx"
    app.dependency_overrides[get_purchase_repository] = lambda: PurchaseRepository(
        excel_file_path=missing_file
    )

    try:
        response = client.get("/api/purchases/data-profile")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["file_exists"] is False
    assert payload["data_source_status"]["status"] == "missing"


def test_purchase_data_profile_returns_excel_metadata(tmp_path: Path) -> None:
    excel_file = tmp_path / "temporary_source.xlsx"
    dataframe = pd.DataFrame(
        {
            "column_a": [1, 2],
            "column_b": ["x", None],
        }
    )
    dataframe.to_excel(excel_file, sheet_name="source", index=False)
    app.dependency_overrides[get_purchase_repository] = lambda: PurchaseRepository(
        excel_file_path=excel_file
    )

    try:
        response = client.get("/api/purchases/data-profile")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["file_exists"] is True
    assert payload["sheet_names"] == ["source"]
    assert payload["row_count"] == 2
    assert payload["column_count"] == 2
    assert "rows" not in payload
