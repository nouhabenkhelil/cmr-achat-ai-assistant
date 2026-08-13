import pandas as pd
import pytest

from app.services.purchase_analysis_service import (
    MissingRequiredColumnsError,
    calculate_total_purchase_amount,
    filter_orders_by_supplier,
    rank_suppliers_by_amount,
    rank_suppliers_by_order_count,
    summarize_purchases,
    validate_required_columns,
)


def test_validate_required_columns_raises_clear_business_error() -> None:
    dataframe = pd.DataFrame({"supplier_name": ["A"]})

    with pytest.raises(MissingRequiredColumnsError) as error:
        validate_required_columns(dataframe, ["supplier_name", "purchase_order_id"])

    assert error.value.missing_columns == ["purchase_order_id"]


def test_calculate_total_purchase_amount_uses_total_amount_when_available() -> None:
    dataframe = pd.DataFrame({"total_amount": [100, 250.5, None]})

    total = calculate_total_purchase_amount(dataframe)

    assert total == 350.5


def test_calculate_total_purchase_amount_can_compute_from_price_and_quantity() -> None:
    dataframe = pd.DataFrame(
        {
            "unit_price": [10, 5],
            "quantity_ordered": [3, 4],
        }
    )

    total = calculate_total_purchase_amount(dataframe)

    assert total == 50.0


def test_calculate_total_purchase_amount_requires_amount_source() -> None:
    dataframe = pd.DataFrame({"supplier_name": ["A"]})

    with pytest.raises(MissingRequiredColumnsError) as error:
        calculate_total_purchase_amount(dataframe)

    assert error.value.missing_columns == ["unit_price", "quantity_ordered"]


def test_rank_suppliers_by_amount_returns_aggregated_ranking() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["A", "B", "A"],
            "total_amount": [100, 300, 250],
        }
    )

    ranking = rank_suppliers_by_amount(dataframe, top_n=1)

    assert ranking.to_dict(orient="records") == [
        {"supplier_name": "A", "total_amount": 350}
    ]


def test_rank_suppliers_by_order_count_uses_distinct_purchase_orders() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["A", "A", "B"],
            "purchase_order_id": ["PO-1", "PO-1", "PO-2"],
        }
    )

    ranking = rank_suppliers_by_order_count(dataframe)

    assert ranking.to_dict(orient="records") == [
        {"supplier_name": "A", "order_count": 1},
        {"supplier_name": "B", "order_count": 1},
    ]


def test_filter_orders_by_supplier_filters_on_logical_supplier_name() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["A", "B", "A"],
            "purchase_order_id": ["PO-1", "PO-2", "PO-3"],
        }
    )

    filtered = filter_orders_by_supplier(dataframe, "A")

    assert filtered["purchase_order_id"].tolist() == ["PO-1", "PO-3"]


def test_summarize_purchases_returns_aggregates_only() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["A", "B", "A"],
            "purchase_order_id": ["PO-1", "PO-2", "PO-3"],
            "unit_price": [10, 20, 5],
            "quantity_ordered": [2, 1, 4],
        }
    )

    summary = summarize_purchases(dataframe)

    assert summary == {
        "line_count": 3,
        "total_purchase_amount": 60.0,
        "purchase_order_count": 3,
        "supplier_count": 2,
    }
