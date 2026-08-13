from pathlib import Path

import pandas as pd

from app.data_access.excel_loader import ExcelLoader


def test_build_profile_returns_missing_status_when_file_does_not_exist(tmp_path: Path) -> None:
    loader = ExcelLoader()
    missing_file = tmp_path / "missing.xlsx"

    profile = loader.build_profile(missing_file)

    assert profile.file_exists is False
    assert profile.data_source_status.status == "missing"
    assert profile.sheet_names == []
    assert profile.row_count == 0
    assert profile.columns == []


def test_build_profile_returns_metadata_without_rows(tmp_path: Path) -> None:
    loader = ExcelLoader()
    excel_file = tmp_path / "temporary_source.xlsx"
    dataframe = pd.DataFrame(
        {
            "column_a": [1, 1, None],
            "column_b": ["x", "x", "z"],
        }
    )
    dataframe.to_excel(excel_file, sheet_name="source", index=False)

    profile = loader.build_profile(excel_file)

    assert profile.file_exists is True
    assert profile.sheet_names == ["source"]
    assert profile.selected_sheet == "source"
    assert profile.row_count == 3
    assert profile.column_count == 2
    assert profile.columns == ["column_a", "column_b"]
    assert profile.missing_values_by_column["column_a"] == 1
    assert profile.duplicate_row_count == 1
    assert not hasattr(profile, "rows")


def test_build_profile_rejects_unsupported_extension(tmp_path: Path) -> None:
    loader = ExcelLoader()
    unsupported_file = tmp_path / "source.csv"
    unsupported_file.write_text("column_a,column_b\n1,x\n", encoding="utf-8")

    profile = loader.build_profile(unsupported_file)

    assert profile.file_exists is True
    assert profile.data_source_status.status == "unsupported_extension"
    assert profile.data_source_status.is_supported_extension is False
