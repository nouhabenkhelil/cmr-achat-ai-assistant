from pydantic import BaseModel, Field


class PurchaseToolInfo(BaseModel):
    name: str
    description: str
    required_logical_columns: list[str] = Field(default_factory=list)
    optional_logical_columns: list[str] = Field(default_factory=list)
    status: str = "candidate"


class PurchaseToolCatalogResponse(BaseModel):
    tools: list[PurchaseToolInfo] = Field(default_factory=list)
