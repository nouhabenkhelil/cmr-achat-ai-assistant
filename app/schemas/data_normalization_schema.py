from pydantic import BaseModel, Field


class ColumnMappingValidationRequest(BaseModel):
    raw_columns: list[str] = Field(default_factory=list)
    mapping: dict[str, str] = Field(default_factory=dict)


class ColumnMappingValidationResponse(BaseModel):
    is_valid: bool
    valid_mappings: dict[str, str] = Field(default_factory=dict)
    missing_raw_columns: list[str] = Field(default_factory=list)
    unknown_logical_columns: list[str] = Field(default_factory=list)
    empty_logical_columns: list[str] = Field(default_factory=list)
    empty_raw_columns: list[str] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)


class NormalizedDataProfileRequest(BaseModel):
    mapping: dict[str, str] = Field(default_factory=dict)
    sheet_name: str | None = None


class NormalizedDataProfileResponse(BaseModel):
    file_exists: bool = False
    status: str
    message: str
    row_count: int = Field(default=0, ge=0)
    column_count: int = Field(default=0, ge=0)
    normalized_columns: list[str] = Field(default_factory=list)
    dtypes: dict[str, str] = Field(default_factory=dict)
    missing_values_by_column: dict[str, int] = Field(default_factory=dict)
    duplicate_row_count: int = Field(default=0, ge=0)
    available_logical_columns: list[str] = Field(default_factory=list)
    possible_features: list[str] = Field(default_factory=list)
    unavailable_features: list[str] = Field(default_factory=list)
    mapping_validation: ColumnMappingValidationResponse | None = None
