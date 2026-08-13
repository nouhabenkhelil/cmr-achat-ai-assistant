from pydantic import BaseModel, Field


class LogicalColumn(BaseModel):
    name: str
    description: str


class ColumnMapping(BaseModel):
    logical_column_name: str
    source_column_name: str | None = None
    is_confirmed: bool = False


class FeatureRequirement(BaseModel):
    feature_name: str
    description: str
    required_columns: list[str] = Field(default_factory=list)
    alternative_column_groups: list[list[str]] = Field(default_factory=list)


class FeatureAvailability(BaseModel):
    feature_name: str
    is_available: bool
    available_columns: list[str] = Field(default_factory=list)
    missing_columns: list[str] = Field(default_factory=list)
    satisfied_by: list[str] = Field(default_factory=list)
    requirement: FeatureRequirement


class MappingAnalysisRequest(BaseModel):
    available_logical_columns: list[str] = Field(default_factory=list)


class MappingAnalysisResponse(BaseModel):
    available_logical_columns: list[str] = Field(default_factory=list)
    features: list[FeatureAvailability] = Field(default_factory=list)
