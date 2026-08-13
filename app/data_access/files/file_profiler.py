from pathlib import Path
import re
from collections import Counter

import pandas as pd

from app.data_access.files.csv_loader import (
    CsvFileMissingError,
    CsvLoader,
    CsvLoaderError,
    UnsupportedCsvExtensionError,
)
from app.schemas.file_profile_schema import FileProfile


NUMERIC_HEADER_PATTERN = re.compile(r"^[+-]?(\d+([.,]\d+)?|[.,]\d+)$")
DATE_HEADER_PATTERNS = (
    re.compile(r"^\d{4}[-/]\d{1,2}[-/]\d{1,2}$"),
    re.compile(r"^\d{1,2}[-/]\d{1,2}[-/]\d{2,4}$"),
)
ROW_CODE_HEADER_PATTERN = re.compile(r"^(?=.*\d)[A-Za-z]{1,12}\d{3,}[A-Za-z0-9_-]*$")


class FileProfiler:
    def __init__(self, csv_loader: CsvLoader | None = None) -> None:
        self._csv_loader = csv_loader or CsvLoader()

    def profile_csv(self, file_path: Path) -> FileProfile:
        if not self._csv_loader.file_exists(file_path):
            return self._empty_profile(
                file_path=file_path,
                file_exists=False,
                status="missing",
                error="Le fichier CSV n'est pas disponible localement.",
            )

        if not self._csv_loader.has_supported_extension(file_path):
            return self._empty_profile(
                file_path=file_path,
                file_exists=True,
                status="unsupported_extension",
                error="Le fichier doit avoir une extension .csv.",
            )

        try:
            dataframe = self._csv_loader.load(file_path)
        except CsvFileMissingError as exc:
            return self._empty_profile(file_path, False, "missing", str(exc))
        except UnsupportedCsvExtensionError as exc:
            return self._empty_profile(file_path, True, "unsupported_extension", str(exc))
        except CsvLoaderError as exc:
            return self._empty_profile(file_path, True, "error", str(exc))

        original_columns = [
            str(column) for column in dataframe.attrs.get("original_columns", dataframe.columns)
        ]
        cleaned_columns = [
            str(column) for column in dataframe.attrs.get("cleaned_columns", dataframe.columns)
        ]
        column_name_changes = dataframe.attrs.get("column_name_changes", [])
        header_quality, header_warnings, should_redact_header_names = (
            self._diagnose_header_quality(cleaned_columns)
        )
        output_columns = self._safe_output_columns(
            cleaned_columns,
            should_redact_header_names=should_redact_header_names,
        )
        output_original_columns = self._safe_output_columns(
            original_columns,
            should_redact_header_names=should_redact_header_names,
        )
        safe_column_name_changes = [] if should_redact_header_names else column_name_changes
        dtypes = self._dtypes_by_column(dataframe, output_columns)
        missing_values = self._missing_values_by_column(dataframe, output_columns)

        return FileProfile(
            file_name=file_path.name,
            file_path=str(file_path),
            file_exists=True,
            row_count=int(len(dataframe.index)),
            column_count=int(len(dataframe.columns)),
            columns=output_columns,
            original_columns=output_original_columns,
            cleaned_columns=output_columns,
            column_name_changes=safe_column_name_changes,
            dtypes=dtypes,
            missing_values_by_column=missing_values,
            duplicate_row_count=int(dataframe.duplicated().sum()),
            empty_columns=self._empty_columns(dataframe, output_columns),
            constant_columns=self._constant_columns(dataframe, output_columns),
            header_quality=header_quality,
            header_warnings=header_warnings,
            status="available",
            error=None,
            sensitive_preview_enabled=False,
        )

    def profile_many(self, file_paths: list[Path]) -> list[FileProfile]:
        return [self.profile_csv(file_path) for file_path in file_paths]

    def _empty_profile(
        self,
        file_path: Path,
        file_exists: bool,
        status: str,
        error: str | None,
    ) -> FileProfile:
        return FileProfile(
            file_name=file_path.name,
            file_path=str(file_path),
            file_exists=file_exists,
            status=status,
            error=error,
            sensitive_preview_enabled=False,
        )

    def _diagnose_header_quality(self, columns: list[str]) -> tuple[str, list[str], bool]:
        if not columns:
            return "unknown", ["header_absent_or_empty"], False

        warnings: list[str] = []
        empty_column_count = sum(1 for column in columns if self._is_empty_header(column))
        duplicate_column_count = self._duplicate_column_count(columns)
        numeric_like_count = sum(1 for column in columns if self._looks_numeric(column))
        date_like_count = sum(1 for column in columns if self._looks_like_date(column))
        row_code_like_count = sum(1 for column in columns if self._looks_like_row_code(column))

        if empty_column_count:
            warnings.append("empty_column_names_detected")
        if duplicate_column_count:
            warnings.append("duplicate_column_names_after_cleaning_detected")
        if numeric_like_count >= self._suspicious_threshold(columns):
            warnings.append("several_column_names_look_numeric")
        if date_like_count >= self._suspicious_threshold(columns):
            warnings.append("several_column_names_look_like_dates")
        if row_code_like_count >= self._suspicious_threshold(columns):
            warnings.append("several_column_names_look_like_row_codes")

        should_redact_header_names = any(
            warning
            in {
                "several_column_names_look_numeric",
                "several_column_names_look_like_dates",
                "several_column_names_look_like_row_codes",
            }
            for warning in warnings
        )
        if should_redact_header_names:
            warnings.append("suspicious_header_names_redacted")

        header_quality = "suspicious" if warnings else "valid"
        return header_quality, warnings, should_redact_header_names

    def _safe_output_columns(
        self,
        columns: list[str],
        should_redact_header_names: bool,
    ) -> list[str]:
        if not should_redact_header_names:
            return columns

        return [f"column_{index + 1}" for index in range(len(columns))]

    def _dtypes_by_column(self, dataframe: pd.DataFrame, output_columns: list[str]) -> dict[str, str]:
        return {
            output_column: str(dataframe.dtypes.iloc[index])
            for index, output_column in enumerate(output_columns)
        }

    def _missing_values_by_column(
        self,
        dataframe: pd.DataFrame,
        output_columns: list[str],
    ) -> dict[str, int]:
        missing_values = dataframe.isna().sum()
        return {
            output_column: int(missing_values.iloc[index])
            for index, output_column in enumerate(output_columns)
        }

    def _empty_columns(self, dataframe: pd.DataFrame, output_columns: list[str]) -> list[str]:
        return [
            output_columns[index]
            for index in range(len(dataframe.columns))
            if dataframe.iloc[:, index].isna().all()
        ]

    def _constant_columns(self, dataframe: pd.DataFrame, output_columns: list[str]) -> list[str]:
        constant_columns: list[str] = []
        for index in range(len(dataframe.columns)):
            series = dataframe.iloc[:, index]
            if series.isna().all():
                continue
            if int(series.nunique(dropna=True)) == 1:
                constant_columns.append(output_columns[index])
        return constant_columns

    def _duplicate_column_count(self, columns: list[str]) -> int:
        counts = Counter(columns)
        return sum(count - 1 for count in counts.values() if count > 1)

    def _suspicious_threshold(self, columns: list[str]) -> int:
        return max(2, int(len(columns) * 0.25))

    def _is_empty_header(self, column: str) -> bool:
        return column == "" or column.lower().startswith("unnamed:")

    def _looks_numeric(self, column: str) -> bool:
        return bool(NUMERIC_HEADER_PATTERN.match(column.strip()))

    def _looks_like_date(self, column: str) -> bool:
        return any(pattern.match(column.strip()) for pattern in DATE_HEADER_PATTERNS)

    def _looks_like_row_code(self, column: str) -> bool:
        return bool(ROW_CODE_HEADER_PATTERN.match(column.strip()))
