import logging
from pathlib import Path

import pandas as pd

from app.core.config import get_settings
from app.data_access.excel_loader import ExcelLoader
from app.repositories.base_repository import BaseRepository
from app.schemas.data_normalization_schema import NormalizedDataProfileResponse
from app.schemas.purchase_data_schema import ExcelDataProfile
from app.services.data_normalization_service import (
    MappingValidationError,
    build_normalized_data_profile,
    normalize_dataframe_columns,
)

logger = logging.getLogger(__name__)


class PurchaseRepository(BaseRepository):
    def __init__(
        self,
        excel_loader: ExcelLoader | None = None,
        excel_file_path: Path | None = None,
    ) -> None:
        settings = get_settings()
        super().__init__(
            source_file_path=settings.achat_csv_path,
            mapping_file_path=Path("config/mappings/achat_mapping.validated.json"),
        )
        self._excel_loader = excel_loader or ExcelLoader(source_type=settings.data_source_type)
        self._excel_file_path = excel_file_path or settings.excel_file_path

    @property
    def source_loaded(self) -> bool:
        return self._excel_loader.file_exists(self._excel_file_path)

    def get_data_profile(self, sheet_name: str | None = None) -> ExcelDataProfile:
        logger.info("excel_profile_requested has_sheet_name=%s", sheet_name is not None)
        return self._excel_loader.build_profile(
            file_path=self._excel_file_path,
            sheet_name=sheet_name,
        )

    def get_normalized_data_profile(
        self,
        mapping: dict[str, str],
        sheet_name: str | None = None,
    ) -> NormalizedDataProfileResponse:
        logger.info(
            "normalized_profile_requested mapping_size=%s has_sheet_name=%s",
            len(mapping),
            sheet_name is not None,
        )
        source_status = self._excel_loader.build_status(self._excel_file_path)
        if source_status.status != "available":
            if source_status.status == "missing":
                logger.warning("excel_file_not_available operation=normalized_profile")
            else:
                logger.warning(
                    "excel_source_unavailable operation=normalized_profile status=%s",
                    source_status.status,
                )
            return NormalizedDataProfileResponse(
                file_exists=source_status.file_exists,
                status=source_status.status,
                message=source_status.message,
            )

        dataframe = self._excel_loader.load_sheet(
            file_path=self._excel_file_path,
            sheet_name=sheet_name,
        )
        logger.info(
            "excel_loaded operation=normalized_profile row_count=%s column_count=%s",
            len(dataframe.index),
            len(dataframe.columns),
        )

        try:
            profile = build_normalized_data_profile(df=dataframe, mapping=mapping)
            logger.info(
                "normalization_completed operation=normalized_profile column_count=%s",
                profile.column_count,
            )
            return profile
        except MappingValidationError as error:
            logger.warning(
                "mapping_validation_failed operation=normalized_profile missing_raw_columns=%s unknown_logical_columns=%s",
                error.validation.missing_raw_columns,
                error.validation.unknown_logical_columns,
            )
            return NormalizedDataProfileResponse(
                file_exists=True,
                status="invalid_mapping",
                message="Le mapping fourni ne correspond pas aux colonnes du fichier.",
                mapping_validation=error.validation,
            )

    def load_normalized_purchase_dataframe(
        self,
        mapping: dict[str, str],
        sheet_name: str | None = None,
    ) -> pd.DataFrame:
        logger.info(
            "excel_load_attempt operation=tool_execution mapping_size=%s has_sheet_name=%s",
            len(mapping),
            sheet_name is not None,
        )
        source_status = self._excel_loader.build_status(self._excel_file_path)
        if source_status.status == "missing":
            logger.warning("excel_file_not_available operation=tool_execution")
            raise FileNotFoundError(source_status.message)
        if source_status.status != "available":
            logger.warning(
                "excel_source_unavailable operation=tool_execution status=%s",
                source_status.status,
            )
            raise ValueError(source_status.message)

        dataframe = self._excel_loader.load_sheet(
            file_path=self._excel_file_path,
            sheet_name=sheet_name,
        )
        logger.info(
            "excel_loaded operation=tool_execution row_count=%s column_count=%s",
            len(dataframe.index),
            len(dataframe.columns),
        )
        try:
            normalized_dataframe = normalize_dataframe_columns(df=dataframe, mapping=mapping)
        except MappingValidationError as error:
            logger.warning(
                "mapping_validation_failed operation=tool_execution missing_raw_columns=%s unknown_logical_columns=%s",
                error.validation.missing_raw_columns,
                error.validation.unknown_logical_columns,
            )
            raise

        logger.info(
            "normalization_completed operation=tool_execution column_count=%s",
            len(normalized_dataframe.columns),
        )
        return normalized_dataframe


def get_purchase_repository() -> PurchaseRepository:
    return PurchaseRepository()
