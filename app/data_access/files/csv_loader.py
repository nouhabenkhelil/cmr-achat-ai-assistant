from pathlib import Path
import re

import pandas as pd


SUPPORTED_CSV_EXTENSIONS = {".csv"}
CSV_ENCODINGS = ("utf-8-sig", "utf-8", "latin-1")
BOM_CHARACTER = "\ufeff"


class CsvLoaderError(Exception):
    """Base class for controlled CSV loading errors."""


class CsvFileMissingError(FileNotFoundError, CsvLoaderError):
    """Raised when the configured CSV file is not available locally."""


class UnsupportedCsvExtensionError(ValueError, CsvLoaderError):
    """Raised when a configured file is not a CSV file."""


class CsvReadError(CsvLoaderError):
    """Raised when pandas cannot parse a supported CSV file."""


class CsvLoader:
    def file_exists(self, file_path: Path) -> bool:
        return file_path.exists() and file_path.is_file()

    def has_supported_extension(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in SUPPORTED_CSV_EXTENSIONS

    def load(self, file_path: Path) -> pd.DataFrame:
        if not self.file_exists(file_path):
            raise CsvFileMissingError(
                "Le fichier CSV n'est pas disponible localement."
            )

        if not self.has_supported_extension(file_path):
            raise UnsupportedCsvExtensionError(
                "Le fichier doit avoir une extension .csv."
            )

        for encoding in CSV_ENCODINGS:
            try:
                dataframe = self._read_with_encoding(
                    file_path=file_path,
                    encoding=encoding,
                )
                return self._clean_columns(dataframe)

            except UnicodeDecodeError:
                continue

            except pd.errors.ParserError as exc:
                raise CsvReadError(
                    "Le fichier CSV n'a pas pu etre analyse."
                ) from exc

        raise CsvReadError(
            "Le fichier CSV n'a pas pu etre decode."
        )

    def _read_with_encoding(
        self,
        file_path: Path,
        encoding: str,
    ) -> pd.DataFrame:

        try:
            return pd.read_csv(
                file_path,
                encoding=encoding,
                sep=None,
                engine="python",
            )

        except ValueError:
            return pd.read_csv(
                file_path,
                encoding=encoding,
            )

    def _clean_columns(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:

        original_columns = [
            str(column)
            for column in dataframe.columns
        ]

        cleaned_columns = make_columns_unique(
            [
                clean_column_name(column)
                for column in original_columns
            ]
        )

        dataframe = dataframe.copy()

        dataframe.columns = cleaned_columns

        dataframe.attrs["original_columns"] = original_columns

        dataframe.attrs["cleaned_columns"] = cleaned_columns

        dataframe.attrs["column_name_changes"] = [
            {
                "index": index,
                "original_name": original_column,
                "cleaned_name": cleaned_column,
            }
            for index, (original_column, cleaned_column) in enumerate(
                zip(
                    original_columns,
                    cleaned_columns,
                    strict=True,
                )
            )
            if original_column != cleaned_column
        ]

        return dataframe


def clean_column_name(name: str) -> str:
    cleaned_name = str(name).replace(
        BOM_CHARACTER,
        "",
    )

    cleaned_name = cleaned_name.strip()

    return re.sub(
        r"\s+",
        " ",
        cleaned_name,
    )


def make_columns_unique(columns: list[str]) -> list[str]:
    counters: dict[str, int] = {}

    unique_columns: list[str] = []

    for column in columns:

        if column not in counters:
            counters[column] = 0
            unique_columns.append(column)

        else:
            counters[column] += 1
            unique_columns.append(
                f"{column}.{counters[column]}"
            )

    return unique_columns