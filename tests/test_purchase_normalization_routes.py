from pathlib import Path

import pandas as pd
from fastapi.testclient import TestClient

from app.api.routes.purchase_normalization import get_purchase_repository
from app.main import app
from app.repositories.purchase_repository import PurchaseRepository


client = TestClient(app)


def test_normalization_validate_endpoint_accepts_valid_mapping() -> None:
    response = client.post(
        "/api/purchases/data/normalization/validate",
        json={
            "raw_columns": ["Supplier", "Amount"],
            "mapping": {"supplier_name": "Supplier", "total_amount": "Amount"},
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["is_valid"] is True
    assert payload["valid_mappings"]["supplier_name"] == "Supplier"


def test_normalization_validate_endpoint_reports_missing_raw_column() -> None:
    response = client.post(
        "/api/purchases/data/normalization/validate",
        json={
            "raw_columns": ["Supplier"],
            "mapping": {"total_amount": "Amount"},
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["is_valid"] is False
    assert payload["missing_raw_columns"] == ["Amount"]


def test_normalization_profile_endpoint_returns_missing_status(tmp_path: Path) -> None:
    missing_file = tmp_path / "future_source.xlsx"
    app.dependency_overrides[get_purchase_repository] = lambda: PurchaseRepository(
        excel_file_path=missing_file
    )

    try:
        response = client.post(
            "/api/purchases/data/normalization/profile",
            json={"mapping": {"supplier_name": "Supplier"}, "sheet_name": None},
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["file_exists"] is False
    assert payload["status"] == "missing"
    assert payload["normalized_columns"] == []


def test_normalization_profile_endpoint_returns_metadata_without_rows(tmp_path: Path) -> None:
    excel_file = tmp_path / "temporary_source.xlsx"
    dataframe = pd.DataFrame(
        {
            "Supplier": ["A", "B"],
            "Amount": [100, 200],
        }
    )
    dataframe.to_excel(excel_file, sheet_name="source", index=False)
    app.dependency_overrides[get_purchase_repository] = lambda: PurchaseRepository(
        excel_file_path=excel_file
    )

    try:
        response = client.post(
            "/api/purchases/data/normalization/profile",
            json={
                "mapping": {"supplier_name": "Supplier", "total_amount": "Amount"},
                "sheet_name": "source",
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["file_exists"] is True
    assert payload["status"] == "available"
    assert payload["row_count"] == 2
    assert payload["normalized_columns"] == ["supplier_name", "total_amount"]
    assert "rows" not in payload
