import pandas as pd
import pytest

from app.services.data_normalization_service import (
    MappingValidationError,
    build_normalized_data_profile,
    normalize_dataframe_columns,
    validate_mapping_against_columns,
)


def test_validate_mapping_accepts_valid_mapping() -> None:
    response = validate_mapping_against_columns(
        raw_columns=["Supplier", "Amount"],
        mapping={"supplier_name": "Supplier", "total_amount": "Amount"},
    )

    assert response.is_valid is True
    assert response.valid_mappings == {
        "supplier_name": "Supplier",
        "total_amount": "Amount",
    }
    assert response.errors == []


def test_validate_mapping_reports_missing_raw_column() -> None:
    response = validate_mapping_against_columns(
        raw_columns=["Supplier"],
        mapping={"total_amount": "Amount"},
    )

    assert response.is_valid is False
    assert response.missing_raw_columns == ["Amount"]
    assert response.valid_mappings == {}


def test_validate_mapping_reports_unknown_logical_column() -> None:
    response = validate_mapping_against_columns(
        raw_columns=["Supplier"],
        mapping={"unknown_logical_column": "Supplier"},
    )

    assert response.is_valid is False
    assert response.unknown_logical_columns == ["unknown_logical_column"]


def test_validate_mapping_reports_empty_columns() -> None:
    response = validate_mapping_against_columns(
        raw_columns=["Supplier"],
        mapping={"": "Supplier", "supplier_name": ""},
    )

    assert response.is_valid is False
    assert response.empty_logical_columns == [""]
    assert response.empty_raw_columns == ["supplier_name"]


def test_normalize_dataframe_columns_renames_only_mapped_columns() -> None:
    dataframe = pd.DataFrame(
        {
            "Supplier": ["A"],
            "Amount": [100],
            "Ignored": ["not selected"],
        }
    )

    normalized = normalize_dataframe_columns(
        dataframe,
        {"supplier_name": "Supplier", "total_amount": "Amount"},
    )

    assert normalized.columns.tolist() == ["supplier_name", "total_amount"]
    assert normalized.to_dict(orient="records") == [
        {"supplier_name": "A", "total_amount": 100}
    ]


def test_normalize_dataframe_columns_does_not_modify_original_dataframe() -> None:
    dataframe = pd.DataFrame({"Supplier": ["A"], "Amount": [100]})
    original_columns = dataframe.columns.tolist()

    normalize_dataframe_columns(
        dataframe,
        {"supplier_name": "Supplier", "total_amount": "Amount"},
    )

    assert dataframe.columns.tolist() == original_columns


def test_normalize_dataframe_columns_raises_for_invalid_mapping() -> None:
    dataframe = pd.DataFrame({"Supplier": ["A"]})

    with pytest.raises(MappingValidationError) as error:
        normalize_dataframe_columns(dataframe, {"total_amount": "Amount"})

    assert error.value.validation.missing_raw_columns == ["Amount"]


def test_build_normalized_data_profile_returns_metadata_only() -> None:
    dataframe = pd.DataFrame(
        {
            "Supplier": ["A", "A", "B"],
            "Order": ["PO-1", "PO-1", "PO-2"],
            "Amount": [100, 100, None],
        }
    )

    profile = build_normalized_data_profile(
        dataframe,
        {
            "supplier_name": "Supplier",
            "purchase_order_id": "Order",
            "total_amount": "Amount",
        },
    )

    assert profile.row_count == 3
    assert profile.column_count == 3
    assert profile.normalized_columns == [
        "supplier_name",
        "purchase_order_id",
        "total_amount",
    ]
    assert profile.missing_values_by_column["total_amount"] == 1
    assert profile.duplicate_row_count == 1
    assert "supplier_ranking_by_amount" in profile.possible_features
    assert "rows" not in profile.model_dump()
