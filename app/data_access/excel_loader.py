from pathlib import Path

import pandas as pd

from app.schemas.purchase_data_schema import ColumnProfile, DataSourceStatus, ExcelDataProfile


SUPPORTED_EXCEL_EXTENSIONS = {".xlsx", ".xls"}


class ExcelLoader:
    def __init__(self, source_type: str = "excel") -> None:
        self._source_type = source_type

    def file_exists(self, file_path: Path) -> bool:
        return file_path.exists() and file_path.is_file()

    def has_supported_extension(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in SUPPORTED_EXCEL_EXTENSIONS

    def build_status(self, file_path: Path) -> DataSourceStatus:
        exists = self.file_exists(file_path)
        is_supported_extension = self.has_supported_extension(file_path)

        if not exists:
            status = "missing"
            message = "Le fichier Excel Achats n'est pas encore disponible."
        elif not is_supported_extension:
            status = "unsupported_extension"
            message = "Le fichier doit avoir une extension .xlsx ou .xls."
        else:
            status = "available"
            message = "Le fichier Excel Achats est disponible pour analyse."

        return DataSourceStatus(
            source_type=self._source_type,
            file_path=str(file_path),
            file_exists=exists,
            is_supported_extension=is_supported_extension,
            status=status,
            message=message,
        )

    def list_sheet_names(self, file_path: Path) -> list[str]:
        status = self.build_status(file_path)
        if status.status != "available":
            return []

        with pd.ExcelFile(file_path) as excel_file:
            return list(excel_file.sheet_names)

    def load_sheet(self, file_path: Path, sheet_name: str | None = None) -> pd.DataFrame:
        status = self.build_status(file_path)
        if status.status == "missing":
            raise FileNotFoundError(status.message)
        if status.status == "unsupported_extension":
            raise ValueError(status.message)

        return pd.read_excel(file_path, sheet_name=sheet_name or 0)

    def build_profile(self, file_path: Path, sheet_name: str | None = None) -> ExcelDataProfile:
        status = self.build_status(file_path)
        if status.status != "available":
            return self._empty_profile(file_path=file_path, status=status)

        sheet_names = self.list_sheet_names(file_path)
        selected_sheet = sheet_name or (sheet_names[0] if sheet_names else None)
        dataframe = self.load_sheet(file_path=file_path, sheet_name=selected_sheet)

        columns = [str(column) for column in dataframe.columns]
        dtypes = {str(column): str(dtype) for column, dtype in dataframe.dtypes.items()}
        missing_values = {
            str(column): int(count) for column, count in dataframe.isna().sum().items()
        }
        column_profiles = [
            ColumnProfile(
                name=column,
                dtype=dtypes[column],
                missing_values=missing_values[column],
            )
            for column in columns
        ]

        return ExcelDataProfile(
            file_path=str(file_path),
            file_exists=True,
            sheet_names=sheet_names,
            selected_sheet=selected_sheet,
            row_count=int(len(dataframe.index)),
            column_count=int(len(dataframe.columns)),
            columns=columns,
            dtypes=dtypes,
            missing_values_by_column=missing_values,
            duplicate_row_count=int(dataframe.duplicated().sum()),
            column_profiles=column_profiles,
            data_source_status=status,
        )

    def _empty_profile(self, file_path: Path, status: DataSourceStatus) -> ExcelDataProfile:
        return ExcelDataProfile(
            file_path=str(file_path),
            file_exists=status.file_exists,
            data_source_status=status,
        )
