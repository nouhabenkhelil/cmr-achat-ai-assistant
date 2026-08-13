from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.api.routes.file_profiles import get_settings
from app.core.config import Settings
from app.data_access.files.csv_loader import (
    CsvLoader,
    UnsupportedCsvExtensionError,
    clean_column_name,
)
from app.data_access.files.file_profiler import FileProfiler
from app.main import app


client = TestClient(app)


def test_csv_loader_reads_utf8_with_auto_separator(tmp_path: Path) -> None:
    csv_file = tmp_path / "synthetic_utf8.csv"
    csv_file.write_text("column_a;column_b\n1;x\n2;y\n", encoding="utf-8")

    dataframe = CsvLoader().load(csv_file)

    assert list(dataframe.columns) == ["column_a", "column_b"]
    assert len(dataframe.index) == 2


def test_csv_loader_falls_back_to_latin1(tmp_path: Path) -> None:
    csv_file = tmp_path / "synthetic_latin1.csv"
    csv_file.write_bytes("libelle;code\ncafe accentue: caf\xe9;A1\n".encode("latin-1"))

    dataframe = CsvLoader().load(csv_file)

    assert list(dataframe.columns) == ["libelle", "code"]
    assert len(dataframe.index) == 1


def test_clean_column_name_removes_bom_and_normalizes_spaces() -> None:
    assert clean_column_name("\ufeff  PurchId   ") == "PurchId"
    assert clean_column_name("Supplier    Name") == "Supplier Name"


def test_csv_loader_cleans_bom_from_column_names(tmp_path: Path) -> None:
    csv_file = tmp_path / "synthetic_bom.csv"
    csv_file.write_text("PurchId,\ufeffQTY,  AMOUNT   \nP1,2,10\n", encoding="utf-8")

    dataframe = CsvLoader().load(csv_file)

    assert list(dataframe.columns) == ["PurchId", "QTY", "AMOUNT"]


def test_csv_profiler_keeps_normal_business_column_names(tmp_path: Path) -> None:
    csv_file = tmp_path / "synthetic_business_headers.csv"
    csv_file.write_text(
        "PurchId,DATAAREAID,AMOUNT\n"
        "P1,CMR,10\n",
        encoding="utf-8",
    )

    profile = FileProfiler().profile_csv(csv_file)

    assert profile.columns == ["PurchId", "DATAAREAID", "AMOUNT"]
    assert profile.cleaned_columns == ["PurchId", "DATAAREAID", "AMOUNT"]
    assert profile.header_quality == "valid"
    assert profile.header_warnings == []


def test_csv_profiler_reports_column_name_changes(tmp_path: Path) -> None:
    csv_file = tmp_path / "synthetic_header_changes.csv"
    csv_file.write_text(
        "\ufeffPurchId,  Supplier   Name  \n"
        "P1,S1\n",
        encoding="utf-8",
    )

    profile = FileProfiler().profile_csv(csv_file)

    assert profile.columns == ["PurchId", "Supplier Name"]
    assert profile.cleaned_columns == ["PurchId", "Supplier Name"]
    assert [change.model_dump() for change in profile.column_name_changes] == [
        {
            "index": 1,
            "original_name": "  Supplier   Name  ",
            "cleaned_name": "Supplier Name",
        }
    ]


def test_csv_profiler_detects_suspicious_header_without_real_header(
    tmp_path: Path,
) -> None:
    csv_file = tmp_path / "synthetic_missing_header.csv"
    csv_file.write_text(
        "ITEM485794,S0003273,67,0.0000000000000000,CNY\n"
        "ITEM485795,S0003274,68,1.0000000000000000,EUR\n",
        encoding="utf-8",
    )

    profile = FileProfiler().profile_csv(csv_file)
    payload = profile.model_dump()

    assert profile.header_quality == "suspicious"
    assert "several_column_names_look_numeric" in profile.header_warnings
    assert "suspicious_header_names_redacted" in profile.header_warnings
    assert profile.columns == ["column_1", "column_2", "column_3", "column_4", "column_5"]
    assert profile.cleaned_columns == ["column_1", "column_2", "column_3", "column_4", "column_5"]
    assert "ITEM485794" not in str(payload)
    assert "S0003273" not in str(payload)
    assert "0.0000000000000000" not in str(payload)


def test_csv_profiler_returns_missing_status_when_file_is_absent(tmp_path: Path) -> None:
    missing_file = tmp_path / "not_received_yet.csv"

    profile = FileProfiler().profile_csv(missing_file)

    assert profile.file_name == "not_received_yet.csv"
    assert profile.file_exists is False
    assert profile.status == "missing"
    assert profile.row_count == 0
    assert profile.columns == []


def test_csv_loader_rejects_unsupported_extension_with_controlled_error(
    tmp_path: Path,
) -> None:
    unsupported_file = tmp_path / "synthetic.txt"
    unsupported_file.write_text("column_a,column_b\n1,x\n", encoding="utf-8")

    with pytest.raises(UnsupportedCsvExtensionError):
        CsvLoader().load(unsupported_file)


def test_csv_profiler_returns_controlled_status_for_unsupported_extension(
    tmp_path: Path,
) -> None:
    unsupported_file = tmp_path / "synthetic.xlsx"
    unsupported_file.write_text("column_a,column_b\n1,x\n", encoding="utf-8")

    profile = FileProfiler().profile_csv(unsupported_file)

    assert profile.file_exists is True
    assert profile.status == "unsupported_extension"
    assert profile.error == "Le fichier doit avoir une extension .csv."


def test_csv_profile_is_metadata_only_without_rows_or_cell_values(tmp_path: Path) -> None:
    csv_file = tmp_path / "synthetic_secure.csv"
    csv_file.write_text(
        "column_a,column_b,column_empty,column_constant\n"
        "1,private-value,,same\n"
        "1,another-private-value,,same\n"
        "1,another-private-value,,same\n",
        encoding="utf-8",
    )

    profile = FileProfiler().profile_csv(csv_file)
    payload = profile.model_dump()

    assert profile.status == "available"
    assert profile.file_exists is True
    assert profile.row_count == 3
    assert profile.column_count == 4
    assert profile.duplicate_row_count == 1
    assert profile.empty_columns == ["column_empty"]
    assert "column_constant" in profile.constant_columns
    assert profile.sensitive_preview_enabled is False
    assert "rows" not in payload
    assert "preview" not in payload
    assert "private-value" not in str(payload)
    assert "another-private-value" not in str(payload)


def test_file_profiles_endpoint_returns_missing_profiles_without_real_csv_files(
    tmp_path: Path,
) -> None:
    settings = Settings(
        achat_csv_path=tmp_path / "Achat Stagiaires.csv",
        vente_csv_path=tmp_path / "sales stagiaire.csv",
        stock_csv_path=tmp_path / "Stock Stagiaires.csv",
        production_csv_path=tmp_path / "Production Stagaires.csv",
        stock_on_hand_csv_path=tmp_path / "Stock On Hand.csv",
    )
    app.dependency_overrides[get_settings] = lambda: settings

    try:
        response = client.get("/api/data/files/profile")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    payload = response.json()
    assert len(payload["profiles"]) == 5
    assert {profile["status"] for profile in payload["profiles"]} == {"missing"}
    assert all(profile["file_exists"] is False for profile in payload["profiles"])


def test_openapi_contains_file_profiles_endpoint() -> None:
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert "/api/data/files/profile" in response.json()["paths"]
