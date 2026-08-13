from dataclasses import dataclass, field
import json
import logging
from pathlib import Path
from typing import Any

import pandas as pd

from app.api.routes import mapping
from app.data_access.files.csv_loader import CsvFileMissingError, CsvLoader


logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class RepositoryDataResult:
    dataframe: pd.DataFrame
    metadata: dict[str, Any] = field(default_factory=dict)


class RepositoryDataError(Exception):
    def __init__(
        self,
        error_code: str,
        message: str,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self.error_code = error_code
        self.metadata = metadata or {}
        super().__init__(message)


class RepositoryFileNotAvailableError(RepositoryDataError):
    def __init__(self, file_path: Path) -> None:
        super().__init__(
            error_code="file_not_available",
            message="Le fichier CSV n'est pas disponible localement.",
            metadata={"file_path": str(file_path)},
        )


class MissingMappedColumnError(RepositoryDataError):
    def __init__(self, missing_columns: list[str]) -> None:
        self.missing_columns = missing_columns

        super().__init__(
            error_code="missing_column",
            message="Une ou plusieurs colonnes mappees sont absentes du fichier CSV.",
            metadata={
                "missing_columns": missing_columns
            },
        )


class MappingNotValidatedError(RepositoryDataError):
    def __init__(self, mapping_path: Path | None = None) -> None:
        super().__init__(
            error_code="mapping_not_validated",
            message="Le mapping metier valide n'est pas encore disponible pour ce domaine.",
            metadata={
                "mapping_path": str(mapping_path)
                if mapping_path
                else None
            },
        )


class BaseRepository:

    def __init__(
        self,
        source_file_path: Path,
        mapping_file_path: Path | None = None,
        csv_loader: CsvLoader | None = None,
    ) -> None:

        self._source_file_path = source_file_path
        self._mapping_file_path = mapping_file_path
        self._csv_loader = csv_loader or CsvLoader()


    @property
    def source_file_path(self) -> Path:
        return self._source_file_path


    @property
    def mapping_file_path(self) -> Path | None:
        return self._mapping_file_path


    @property
    def source_loaded(self) -> bool:
        return self._csv_loader.file_exists(
            self._source_file_path
        )


    def load_raw_dataframe(self) -> pd.DataFrame:

        try:

            dataframe = self._csv_loader.load(
                self._source_file_path
            )

        except CsvFileMissingError as error:

            logger.warning(
                "csv_file_not_available repository=%s file_name=%s",
                self.__class__.__name__,
                self._source_file_path.name,
            )

            raise RepositoryFileNotAvailableError(
                self._source_file_path
            ) from error


        logger.info(
            "csv_loaded repository=%s row_count=%s column_count=%s",
            self.__class__.__name__,
            len(dataframe.index),
            len(dataframe.columns),
        )


        return dataframe.copy(deep=True)



    def load_raw_data(self) -> RepositoryDataResult:

        dataframe = self.load_raw_dataframe()

        return RepositoryDataResult(
            dataframe=dataframe,
            metadata=self._build_metadata(
                dataframe=dataframe,
                status="available",
            ),
        )



    def get_raw_metadata(self) -> dict[str, Any]:

        if not self._csv_loader.file_exists(
            self._source_file_path
        ):

            return self._empty_metadata(
                status="file_not_available",
                message="Le fichier CSV n'est pas disponible localement.",
            )


        dataframe = self.load_raw_dataframe()

        return self._build_metadata(
            dataframe=dataframe,
            status="available",
        )



    def load_normalized_dataframe(
        self,
        mapping: dict[str, str] | None = None,
    ) -> pd.DataFrame:

        raw_dataframe = self.load_raw_dataframe()

        validated_mapping = (
            mapping
            or self._load_validated_mapping()
        )

        return self._normalize_dataframe(
            raw_dataframe,
            validated_mapping,
        )



    def load_normalized_data(
        self,
        mapping: dict[str, str] | None = None,
    ) -> RepositoryDataResult:

        dataframe = self.load_normalized_dataframe(
            mapping=mapping
        )

        return RepositoryDataResult(
            dataframe=dataframe,
            metadata=self._build_metadata(
                dataframe=dataframe,
                status="available",
                normalized_columns=[
                    str(column)
                    for column in dataframe.columns
                ],
            ),
        )



    def _load_validated_mapping(self) -> dict[str, str]:

        if (
            self._mapping_file_path is None
            or not self._mapping_file_path.exists()
        ):
            raise MappingNotValidatedError(
                self._mapping_file_path
            )

        payload = json.loads(
            self._mapping_file_path.read_text(
                encoding="utf-8"
            )
        )

        mapping = payload.get("validated_mapping")

        if not isinstance(mapping, dict) or not mapping:
            raise MappingNotValidatedError(
                self._mapping_file_path
            )

        # Format attendu :
        # {
        #   "logical_name": "RAW_COLUMN"
        # }
        #
        # Exemple :
        # {
        #   "purchase_id": "PURCHID"
        # }

        return {
            str(logical_column): str(raw_column)
            for logical_column, raw_column
            in mapping.items()
        }

    def _normalize_dataframe(
        self,
        dataframe: pd.DataFrame,
        mapping: dict[str, str],
    ) -> pd.DataFrame:

        # mapping :
        # logical_name -> RAW_COLUMN

        missing_columns = sorted(
            [
                raw_column
                for raw_column in mapping.values()
                if raw_column not in dataframe.columns
            ]
        )

        if missing_columns:
            print("DEBUG MISSING:", missing_columns)
            logger.warning(
                "csv_mapping_missing_columns repository=%s missing_column_count=%s",
                self.__class__.__name__,
                len(missing_columns),
            )

            raise MissingMappedColumnError(
                missing_columns
            )

        raw_columns_to_select = list(mapping.values())
        rename_mapping = {
            raw_column: logical_name
            for logical_name, raw_column in mapping.items()
        }

        normalized = (
            dataframe.loc[:, raw_columns_to_select]
            .rename(columns=rename_mapping)
            .copy()
        )

        return normalized

    def _build_metadata(
        self,
        dataframe: pd.DataFrame,
        status: str,
        normalized_columns: list[str] | None = None,
    ) -> dict[str, Any]:

        return {
            "file_name": self._source_file_path.name,
            "file_path": str(
                self._source_file_path
            ),
            "file_exists": True,
            "status": status,
            "row_count": int(
                len(dataframe.index)
            ),
            "column_count": int(
                len(dataframe.columns)
            ),
            "columns": [
                str(column)
                for column in dataframe.columns
            ],
            "dtypes": {
                str(column): str(dtype)
                for column, dtype
                in dataframe.dtypes.items()
            },
            "missing_values_by_column": {
                str(column): int(count)
                for column, count
                in dataframe.isna().sum().items()
            },
            "duplicate_row_count": int(
                dataframe.duplicated().sum()
            ),
            "normalized_columns":
                normalized_columns or [],
        }

    def _empty_metadata(
        self,
        status: str,
        message: str,
    ) -> dict[str, Any]:

        return {
            "file_name": self._source_file_path.name,
            "file_path": str(
                self._source_file_path
            ),
            "file_exists": False,
            "status": status,
            "message": message,
            "row_count": 0,
            "column_count": 0,
            "columns": [],
            "normalized_columns": [],
        }