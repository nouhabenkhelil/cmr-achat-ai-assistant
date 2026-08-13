from pathlib import Path

from scripts.check_git_data_safety import build_warning_message, find_sensitive_data_files


def test_find_sensitive_data_files_detects_excel_csv_and_parquet(tmp_path: Path) -> None:
    raw_dir = tmp_path / "raw"
    processed_dir = tmp_path / "processed"
    raw_dir.mkdir()
    processed_dir.mkdir()
    (raw_dir / "source.xlsx").write_text("placeholder", encoding="utf-8")
    (raw_dir / "notes.txt").write_text("not sensitive for this check", encoding="utf-8")
    (processed_dir / "extract.csv").write_text("placeholder", encoding="utf-8")
    (processed_dir / "table.parquet").write_text("placeholder", encoding="utf-8")

    files = find_sensitive_data_files((raw_dir, processed_dir))

    assert sorted(file.name for file in files) == [
        "extract.csv",
        "source.xlsx",
        "table.parquet",
    ]


def test_build_warning_message_mentions_github_when_files_are_found() -> None:
    message = build_warning_message([Path("data/raw/source.xlsx")])

    assert "AVERTISSEMENT" in message
    assert "GitHub" in message
    assert "ne supprime rien" in message


def test_build_warning_message_reports_ok_without_sensitive_files() -> None:
    message = build_warning_message([])

    assert message.startswith("OK:")
