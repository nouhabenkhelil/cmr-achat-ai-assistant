from pydantic import BaseModel, Field


class ColumnNameChange(BaseModel):
    index: int = Field(ge=0)
    original_name: str
    cleaned_name: str


class FileProfile(BaseModel):
    file_name: str
    file_path: str
    file_exists: bool
    row_count: int = Field(default=0, ge=0)
    column_count: int = Field(default=0, ge=0)
    columns: list[str] = Field(default_factory=list)
    original_columns: list[str] = Field(default_factory=list)
    cleaned_columns: list[str] = Field(default_factory=list)
    column_name_changes: list[ColumnNameChange] = Field(default_factory=list)
    dtypes: dict[str, str] = Field(default_factory=dict)
    missing_values_by_column: dict[str, int] = Field(default_factory=dict)
    duplicate_row_count: int = Field(default=0, ge=0)
    empty_columns: list[str] = Field(default_factory=list)
    constant_columns: list[str] = Field(default_factory=list)
    header_quality: str = "unknown"
    header_warnings: list[str] = Field(default_factory=list)
    status: str
    error: str | None = None
    sensitive_preview_enabled: bool = False


class FileProfilesResponse(BaseModel):
    profiles: list[FileProfile] = Field(default_factory=list)
