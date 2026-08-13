import pandas as pd

from app.services.purchase_kpi_service import PurchaseKPIService
from app.services.purchase_analysis_service import get_available_purchase_kpis


def test_calculate_total_purchase_amount() -> None:
    service = PurchaseKPIService()
    dataframe = pd.DataFrame({"total_amount": [100, 200]})

    assert service.calculate_total_purchase_amount(dataframe) == 300.0


def test_calculate_purchase_order_count() -> None:
    service = PurchaseKPIService()
    dataframe = pd.DataFrame({"purchase_order_id": ["PO001", "PO002", "PO001"]})

    assert service.calculate_purchase_order_count(dataframe) == 2


def test_calculate_supplier_count() -> None:
    service = PurchaseKPIService()
    dataframe = pd.DataFrame({"supplier_name": ["A", "B", "A"]})

    assert service.calculate_supplier_count(dataframe) == 2


def test_purchase_kpi_catalog_contains_expected_entries() -> None:
    catalog = get_available_purchase_kpis()
    names = [entry["name"] for entry in catalog]

    assert "total_purchase_amount" in names
    assert "purchase_order_count" in names
    assert "supplier_count" in names
from app.services.purchase_kpi_service import (
    PurchaseKPIService
)


def test_total_purchase_amount():

    df = pd.DataFrame(
        {
            "total_amount":[100,200]
        }
    )


    service = PurchaseKPIService()


    result = (
        service.calculate_total_purchase_amount(df)
    )


    assert result == 300



def test_purchase_order_count():

    df = pd.DataFrame(
        {
            "purchase_order_id":
            [
                "PO1",
                "PO2",
                "PO1"
            ]
        }
    )


    service = PurchaseKPIService()


    result = (
        service.calculate_purchase_order_count(df)
    )


    assert result == 2



def test_supplier_count():

    df = pd.DataFrame(
        {
            "supplier_name":
            [
                "A",
                "B",
                "A"
            ]
        }
    )


    service = PurchaseKPIService()


    result = (
        service.calculate_supplier_count(df)
    )


    assert result == 2
def test_purchase_kpi_catalog():

    from app.services.purchase_analysis_service import (
        get_available_purchase_kpis
    )


    result = get_available_purchase_kpis()


    names = [
        item["name"]
        for item in result
    ]


    assert "total_purchase_amount" in names
    assert "purchase_order_count" in names
    assert "supplier_count" in names