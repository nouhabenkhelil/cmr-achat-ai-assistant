import json
from pathlib import Path

import pandas as pd
import pytest

from app.core.config import Settings
from app.repositories.base_repository import (
    BaseRepository,
    MappingNotValidatedError,
    MissingMappedColumnError,
    RepositoryFileNotAvailableError,
)
from app.repositories.production_repository import ProductionRepository
from app.repositories.purchase_repository import PurchaseRepository
from app.repositories.sales_repository import SalesRepository
from app.repositories.stock_repository import StockRepository


def test_base_repository_loads_and_normalizes_validated_mapping(tmp_path: Path) -> None:
    csv_file = tmp_path / "source.csv"
    mapping_file = tmp_path / "mapping.validated.json"
    csv_file.write_text("Raw A,Raw B,Ignored\n1,x,secret\n2,y,secret\n", encoding="utf-8")
    _write_mapping(mapping_file, {"logical_a": "Raw A", "logical_b": "Raw B"})
    repository = BaseRepository(csv_file, mapping_file)

    result = repository.load_normalized_data()

    assert list(result.dataframe.columns) == ["logical_a", "logical_b"]
    assert result.dataframe.to_dict(orient="records") == [
        {"logical_a": 1, "logical_b": "x"},
        {"logical_a": 2, "logical_b": "y"},
    ]
    assert result.metadata["row_count"] == 2
    assert result.metadata["normalized_columns"] == ["logical_a", "logical_b"]
    assert "Ignored" not in result.dataframe.columns


def test_base_repository_missing_source_raises_controlled_error(tmp_path: Path) -> None:
    repository = BaseRepository(tmp_path / "missing.csv", tmp_path / "mapping.json")

    with pytest.raises(RepositoryFileNotAvailableError) as error:
        repository.load_raw_dataframe()

    assert error.value.error_code == "file_not_available"


def test_base_repository_missing_mapped_column_raises_controlled_error(
    tmp_path: Path,
) -> None:
    csv_file = tmp_path / "source.csv"
    mapping_file = tmp_path / "mapping.validated.json"
    csv_file.write_text("Raw A,Present\n1,z\n", encoding="utf-8")
    _write_mapping(mapping_file, {"logical_a": "Raw A", "logical_b": "Missing Raw"})
    repository = BaseRepository(csv_file, mapping_file)

    with pytest.raises(MissingMappedColumnError) as error:
        repository.load_normalized_dataframe()

    assert error.value.error_code == "missing_column"
    assert error.value.missing_columns == ["Missing Raw"]


def test_sales_repository_normalizes_validated_columns(tmp_path):
    csv_path = tmp_path / "SALES Stagaires.csv"

    csv_path.write_text(
        "ITEMID;SALESID;QTYORDERED;SALESPRICE;CURRENCYCODE;LINEAMOUNT;"
        "CONFIRMEDDLV;SALESUNIT;PRICEUNIT;CUSTACCOUNT;"
        "REMAININVENTPHYSICAL;SHIPPINGDATEREQUESTED;"
        "SHIPPINGDATECONFIRMED;RECEIPTDATEREQUESTED;"
        "RECEIPTDATECONFIRMED;QTY;sales_status;dataAreaId\n"
        "ITEM001;SO001;10;25;EUR;250;"
        "2026-01-01;PCS;1;CUST001;"
        "0;2026-01-02;2026-01-03;"
        "2026-01-04;2026-01-05;10;Created;CMR\n",
        encoding="utf-8"
    )

    repo = SalesRepository(csv_file_path=csv_path)

    df = repo.load_normalized_dataframe()

    assert "item_id" in df.columns
    assert "sales_id" in df.columns
    assert "qty_ordered" in df.columns
    assert "line_amount" in df.columns


def test_sales_repository_missing_source_raises_controlled_error(tmp_path: Path) -> None:
    repository = SalesRepository(csv_file_path=tmp_path / "missing_sales.csv")

    with pytest.raises(RepositoryFileNotAvailableError) as error:
        repository.load_raw_dataframe()

    assert error.value.error_code == "file_not_available"


def test_stock_repository_normalizes_stock_on_hand_columns(tmp_path: Path) -> None:
    csv_file = tmp_path / "Stock On Hand.csv"
    mapping_file = tmp_path / "stock_on_hand_mapping.validated.json"
    csv_file.write_text(
        "AVAILPHYSICAL,PHYSICALINVENT,RESERVPHYSICAL,IGNORED\n"
        "5,10,2,x\n",
        encoding="utf-8",
    )
    _write_mapping(
        mapping_file,
        {
            "available_physical_stock": "AVAILPHYSICAL",
            "total_physical_stock": "PHYSICALINVENT",
            "reserved_physical_stock": "RESERVPHYSICAL",
        },
    )
    repository = StockRepository(csv_file_path=csv_file, mapping_file_path=mapping_file)

    normalized = repository.load_normalized_dataframe()

    assert list(normalized.columns) == [
        "available_physical_stock",
        "total_physical_stock",
        "reserved_physical_stock",
    ]
    assert normalized.iloc[0].to_dict() == {
        "available_physical_stock": 5,
        "total_physical_stock": 10,
        "reserved_physical_stock": 2,
    }


def test_stock_repository_missing_source_raises_controlled_error(tmp_path: Path) -> None:
    repository = StockRepository(csv_file_path=tmp_path / "missing_stock.csv")

    with pytest.raises(RepositoryFileNotAvailableError) as error:
        repository.load_raw_dataframe()

    assert error.value.error_code == "file_not_available"


def test_stock_repository_missing_mapped_column_raises_controlled_error(
    tmp_path: Path,
) -> None:
    csv_file = tmp_path / "Stock On Hand.csv"
    mapping_file = tmp_path / "stock_on_hand_mapping.validated.json"
    csv_file.write_text("AVAILPHYSICAL\n5\n", encoding="utf-8")
    _write_mapping(mapping_file, {"reserved_physical_stock": "RESERVPHYSICAL"})
    repository = StockRepository(csv_file_path=csv_file, mapping_file_path=mapping_file)

    with pytest.raises(MissingMappedColumnError) as error:
        repository.load_normalized_dataframe()

    assert error.value.error_code == "missing_column"
    assert error.value.missing_columns == ["RESERVPHYSICAL"]


def test_production_repository_normalizes_validated_columns(tmp_path: Path) -> None:
    csv_file = tmp_path / "Production Stagaires.csv"
    mapping_file = tmp_path / "production_mapping.validated.json"
    csv_file.write_text(
        "DATEWIP,HOURS,TransRefId,ITEMID,ProdStatus,BackOrderStatus,QTYGOOD,QTYERROR,QTYSched\n"
        "2026-01-01,8,MO-1,ITEM-1,Started,NoBackorder,7,1,8\n",
        encoding="utf-8",
    )
    _write_mapping(
        mapping_file,
        {
            "production_date_wip": "DATEWIP",
            "production_hours": "HOURS",
            "manufacturing_order_id": "TransRefId",
            "item_id": "ITEMID",
            "production_status": "ProdStatus",
            "backorder_status": "BackOrderStatus",
            "qty_good": "QTYGOOD",
            "qty_error": "QTYERROR",
            "qty_scheduled": "QTYSched",
        },
    )
    repository = ProductionRepository(csv_file_path=csv_file, mapping_file_path=mapping_file)

    normalized = repository.load_normalized_dataframe()

    assert list(normalized.columns) == [
        "production_date_wip",
        "production_hours",
        "manufacturing_order_id",
        "item_id",
        "production_status",
        "backorder_status",
        "qty_good",
        "qty_error",
        "qty_scheduled",
    ]
    assert normalized["production_status"].tolist() == ["Started"]
    assert normalized["backorder_status"].tolist() == ["NoBackorder"]


def test_production_repository_missing_source_raises_controlled_error(
    tmp_path: Path,
) -> None:
    repository = ProductionRepository(csv_file_path=tmp_path / "missing_production.csv")

    with pytest.raises(RepositoryFileNotAvailableError) as error:
        repository.load_raw_dataframe()

    assert error.value.error_code == "file_not_available"


def test_production_repository_missing_mapped_column_raises_controlled_error(
    tmp_path: Path,
) -> None:
    csv_file = tmp_path / "Production Stagaires.csv"
    mapping_file = tmp_path / "production_mapping.validated.json"
    csv_file.write_text("DATEWIP,HOURS\n2026-01-01,8\n", encoding="utf-8")
    _write_mapping(mapping_file, {"qty_good": "QTYGOOD"})
    repository = ProductionRepository(csv_file_path=csv_file, mapping_file_path=mapping_file)

    with pytest.raises(MissingMappedColumnError) as error:
        repository.load_normalized_dataframe()

    assert error.value.error_code == "missing_column"
    assert error.value.missing_columns == ["QTYGOOD"]


def test_purchase_repository_inherits_base_csv_normalization_without_excel_change(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    csv_file = tmp_path / "purchase Stagaire.csv"
    mapping_file = tmp_path / "achat_mapping.validated.json"
    csv_file.write_text("PURCHID,LINEAMOUNT,ITEMID\nPO-1,100,ITEM-1\n", encoding="utf-8")
    _write_mapping(
        mapping_file,
        {
            "purchase_id": "PURCHID",
            "line_amount": "LINEAMOUNT",
            "item_id": "ITEMID",
        },
    )
    _configure_purchase_settings(monkeypatch, tmp_path, csv_file)
    repository = PurchaseRepository()
    repository._mapping_file_path = mapping_file

    normalized = repository.load_normalized_dataframe()

    assert list(normalized.columns) == ["purchase_id", "line_amount", "item_id"]
    assert repository.source_loaded is False


def test_purchase_repository_csv_missing_source_raises_controlled_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _configure_purchase_settings(monkeypatch, tmp_path, tmp_path / "missing_purchase.csv")
    repository = PurchaseRepository()

    with pytest.raises(RepositoryFileNotAvailableError) as error:
        repository.load_raw_dataframe()

    assert error.value.error_code == "file_not_available"


def test_purchase_repository_csv_missing_mapped_column_raises_controlled_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    csv_file = tmp_path / "purchase Stagaire.csv"
    mapping_file = tmp_path / "achat_mapping.validated.json"
    csv_file.write_text("PURCHID\nPO-1\n", encoding="utf-8")
    _write_mapping(mapping_file, {"line_amount": "LINEAMOUNT"})
    _configure_purchase_settings(monkeypatch, tmp_path, csv_file)
    repository = PurchaseRepository()
    repository._mapping_file_path = mapping_file

    with pytest.raises(MissingMappedColumnError) as error:
        repository.load_normalized_dataframe()

    assert error.value.error_code == "missing_column"
    assert error.value.missing_columns == ["LINEAMOUNT"]


def test_purchase_repository_existing_excel_interface_still_works(tmp_path: Path) -> None:
    excel_file = tmp_path / "temporary_source.xlsx"
    dataframe = pd.DataFrame({"Supplier": ["A"], "Amount": [100]})
    dataframe.to_excel(excel_file, sheet_name="source", index=False)
    repository = PurchaseRepository(excel_file_path=excel_file)

    profile = repository.get_data_profile()

    assert profile.file_exists is True
    assert profile.row_count == 1
    assert profile.column_count == 2


def _write_mapping(path: Path, mapping: dict[str, str]) -> None:
    path.write_text(
        json.dumps(
            {"_status": "validated", "validated_mapping": mapping},
            indent=2,
        ),
        encoding="utf-8",
    )


def _configure_purchase_settings(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    achat_csv_path: Path,
) -> None:
    settings = Settings(
        excel_file_path=tmp_path / "missing_excel.xlsx",
        achat_csv_path=achat_csv_path,
    )
    monkeypatch.setattr(
        "app.repositories.purchase_repository.get_settings",
        lambda: settings,
    )
