from pathlib import Path

import pandas as pd
from fastapi.testclient import TestClient

from app.api.routes.chat import get_chat_service
from app.main import app
from app.repositories.purchase_repository import PurchaseRepository, get_purchase_repository
from app.services.chat_service import ChatService
from app.services.data_normalization_service import normalize_dataframe_columns
from app.services.tool_router import execute_purchase_tool


client = TestClient(app)

SYNTHETIC_MAPPING = {
    "supplier_name": "Supplier",
    "purchase_order_id": "PO Number",
    "order_date": "Order Date",
    "total_amount": "Amount",
    "quantity_ordered": "Quantity",
    "unit_price": "Unit Price",
}


def test_synthetic_excel_profile_endpoint_returns_metadata_without_rows(tmp_path: Path) -> None:
    excel_file = _create_synthetic_excel(tmp_path)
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
    assert payload["row_count"] == 3
    assert payload["column_count"] == 6
    assert set(payload["columns"]) == set(SYNTHETIC_MAPPING.values())
    assert "rows" not in payload


def test_synthetic_mapping_validation_is_valid() -> None:
    response = client.post(
        "/api/purchases/data/normalization/validate",
        json={
            "raw_columns": list(SYNTHETIC_MAPPING.values()),
            "mapping": SYNTHETIC_MAPPING,
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["is_valid"] is True
    assert payload["valid_mappings"] == SYNTHETIC_MAPPING
    assert payload["missing_raw_columns"] == []
    assert payload["unknown_logical_columns"] == []
    assert payload["errors"] == []


def test_synthetic_normalization_renames_columns_without_mutating_original() -> None:
    dataframe = _synthetic_dataframe()
    original_columns = list(dataframe.columns)

    normalized = normalize_dataframe_columns(dataframe, SYNTHETIC_MAPPING)

    assert list(dataframe.columns) == original_columns
    assert {"supplier_name", "purchase_order_id", "order_date", "total_amount"}.issubset(
        normalized.columns
    )
    assert "Supplier" not in normalized.columns
    assert "Amount" not in normalized.columns


def test_synthetic_normalization_profile_endpoint_does_not_expose_rows(
    tmp_path: Path,
) -> None:
    excel_file = _create_synthetic_excel(tmp_path)
    app.dependency_overrides[get_purchase_repository] = lambda: PurchaseRepository(
        excel_file_path=excel_file
    )

    try:
        response = client.post(
            "/api/purchases/data/normalization/profile",
            json={"mapping": SYNTHETIC_MAPPING},
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "available"
    assert payload["normalized_columns"] == list(SYNTHETIC_MAPPING.keys())
    assert "rows" not in payload


def test_synthetic_tool_router_executes_purchase_tools() -> None:
    normalized = normalize_dataframe_columns(_synthetic_dataframe(), SYNTHETIC_MAPPING)

    total = execute_purchase_tool("total_purchase_amount", normalized)
    ranking_by_amount = execute_purchase_tool("supplier_ranking_by_amount", normalized)
    ranking_by_count = execute_purchase_tool("supplier_ranking_by_order_count", normalized)
    summary = execute_purchase_tool("purchase_summary", normalized)

    assert total["total_purchase_amount"] == 5000.0

    amount_by_supplier = {
        item["supplier_name"]: item["total_amount"] for item in ranking_by_amount["items"]
    }
    assert amount_by_supplier == {"Supplier A": 2500, "Supplier B": 2500}

    count_by_supplier = {
        item["supplier_name"]: item["order_count"] for item in ranking_by_count["items"]
    }
    assert count_by_supplier["Supplier A"] == 2
    assert count_by_supplier["Supplier B"] == 1

    assert summary["summary"]["line_count"] == 3
    assert summary["summary"]["total_purchase_amount"] == 5000.0
    assert summary["summary"]["purchase_order_count"] == 3
    assert summary["summary"]["supplier_count"] == 2


def test_synthetic_tool_execution_endpoint_uses_temporary_excel(tmp_path: Path) -> None:
    excel_file = _create_synthetic_excel(tmp_path)
    app.dependency_overrides[get_purchase_repository] = lambda: PurchaseRepository(
        excel_file_path=excel_file
    )

    try:
        response = client.post(
            "/api/purchases/tools/execute",
            json={
                "tool_name": "total_purchase_amount",
                "mapping": SYNTHETIC_MAPPING,
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["tool_name"] == "total_purchase_amount"
    assert payload["result"]["total_purchase_amount"] == 5000.0
    assert payload["error"] is None


def test_synthetic_chat_endpoint_executes_total_amount_with_temporary_excel(
    tmp_path: Path,
) -> None:
    excel_file = _create_synthetic_excel(tmp_path)
    repository = PurchaseRepository(excel_file_path=excel_file)
    app.dependency_overrides[get_chat_service] = lambda: ChatService(repository)

    try:
        response = client.post(
            "/api/chat",
            json={
                "question": "Quel est le montant total des achats ?",
                "mapping": SYNTHETIC_MAPPING,
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["selected_tool"] == "total_purchase_amount"
    assert payload["requires_mapping"] is False
    assert payload["error"] is None
    assert "5000" in payload["answer"]
    assert payload["source"] == "tool_router"


def test_synthetic_chat_requires_mapping_when_absent() -> None:
    response = client.post(
        "/api/chat",
        json={"question": "Quel est le montant total des achats ?"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["requires_mapping"] is True
    assert payload["selected_tool"] == "total_purchase_amount"


def test_synthetic_chat_returns_controlled_error_for_missing_raw_column(
    tmp_path: Path,
) -> None:
    excel_file = _create_synthetic_excel(tmp_path)
    repository = PurchaseRepository(excel_file_path=excel_file)
    app.dependency_overrides[get_chat_service] = lambda: ChatService(repository)
    invalid_mapping = SYNTHETIC_MAPPING | {"total_amount": "Missing Amount"}

    try:
        response = client.post(
            "/api/chat",
            json={
                "question": "Quel est le montant total des achats ?",
                "mapping": invalid_mapping,
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert payload["source"] == "invalid_mapping"
    assert payload["error"] == "invalid_mapping"


def test_synthetic_chat_unknown_question_returns_controlled_response() -> None:
    response = client.post(
        "/api/chat",
        json={"question": "Peux-tu reserver une salle de reunion ?"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["selected_tool"] is None
    assert payload["confidence"] == "low"
    assert payload["requires_mapping"] is False


def test_synthetic_end_to_end_tests_do_not_write_excel_to_data_raw(tmp_path: Path) -> None:
    before = set(Path("data/raw").glob("*.xls*"))

    _create_synthetic_excel(tmp_path)

    after = set(Path("data/raw").glob("*.xls*"))
    assert after == before


def _create_synthetic_excel(tmp_path: Path) -> Path:
    excel_file = tmp_path / "synthetic_purchase_test.xlsx"
    _synthetic_dataframe().to_excel(excel_file, index=False)
    return excel_file


def _synthetic_dataframe() -> pd.DataFrame:
    # These synthetic rows are only for technical tests and do not represent CNT Group data.
    return pd.DataFrame(
        {
            "Supplier": ["Supplier A", "Supplier B", "Supplier A"],
            "PO Number": ["PO-001", "PO-002", "PO-003"],
            "Order Date": ["2026-01-01", "2026-01-02", "2026-01-03"],
            "Amount": [1000, 2500, 1500],
            "Quantity": [10, 25, 15],
            "Unit Price": [100, 100, 100],
        }
    )
