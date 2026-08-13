from app.services.sales_analysis_service import SalesAnalysisService
from app.repositories.sales_repository import SalesRepository


def test_sales_analysis_service_returns_repository_data(tmp_path):

    csv_file = tmp_path / "SALES Stagaires.csv"

    csv_file.write_text(
        "ITEMID;"
        "SALESID;"
        "SALESID;"
        "QTYORDERED;"
        "SALESPRICE;"
        "CURRENCYCODE;"
        "LINEAMOUNT;"
        "CONFIRMEDDLV;"
        "SALESUNIT;"
        "PRICEUNIT;"
        "CUSTACCOUNT;"
        "REMAININVENTPHYSICAL;"
        "SHIPPINGDATEREQUESTED;"
        "SHIPPINGDATECONFIRMED;"
        "RECEIPTDATEREQUESTED;"
        "RECEIPTDATECONFIRMED;"
        "QTY;"
        "sales_status;"
        "dataAreaId\n"

        "ITEM001;"
        "CC001;"
        "SO001;"
        "10;"
        "20;"
        "EUR;"
        "200;"
        "2026-01-01;"
        "EA;"
        "1;"
        "C001;"
        "0;"
        "2026-01-01;"
        "2026-01-02;"
        "2026-01-03;"
        "2026-01-04;"
        "10;"
        "Invoiced;"
        "usa",
        encoding="utf-8",
    )

    repository = SalesRepository(
        csv_file_path=csv_file
    )

    service = SalesAnalysisService(
        repository=repository
    )

    dataframe = service.get_sales_data()

    assert dataframe is not None
    assert "item_id" in dataframe.columns
    assert "sales_order_id" in dataframe.columns