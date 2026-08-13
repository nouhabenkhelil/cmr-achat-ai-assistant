from pydantic import BaseModel, Field


class DataSourceStatus(BaseModel):
    source_type: str
    file_path: str
    file_exists: bool
    is_supported_extension: bool
    status: str
    message: str


class ColumnProfile(BaseModel):
    name: str
    dtype: str
    missing_values: int = Field(ge=0)


class ExcelDataProfile(BaseModel):
    file_path: str
    file_exists: bool
    sheet_names: list[str] = Field(default_factory=list)
    selected_sheet: str | None = None
    row_count: int = Field(default=0, ge=0)
    column_count: int = Field(default=0, ge=0)
    columns: list[str] = Field(default_factory=list)
    dtypes: dict[str, str] = Field(default_factory=dict)
    missing_values_by_column: dict[str, int] = Field(default_factory=dict)
    duplicate_row_count: int = Field(default=0, ge=0)
    column_profiles: list[ColumnProfile] = Field(default_factory=list)
    data_source_status: DataSourceStatus
