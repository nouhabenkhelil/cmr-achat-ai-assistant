from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, Field


class BusinessDomain(str, Enum):
    PURCHASE = "purchase"
    SALES = "sales"
    STOCK = "stock"
    PRODUCTION = "production"


BusinessToolStatus = Literal["candidate", "available", "experimental", "deprecated", "disabled"]
BusinessResultStatus = Literal["success", "partial_success", "failed", "empty"]


class ToolParameter(BaseModel):
    name: str = Field(
        ...,
        min_length=1,
        description="Stable parameter name expected by the business tool.",
    )
    description: str = Field(
        ...,
        min_length=1,
        description="Functional description of the parameter and its expected business meaning.",
    )
    type: str = Field(
        ...,
        min_length=1,
        description="JSON-compatible parameter type, for example string, number, boolean, object, or array.",
    )
    required: bool = Field(
        default=False,
        description="Indicates whether the tool can execute without this parameter.",
    )
    default: Any | None = Field(
        default=None,
        description="Default value applied when the caller omits the parameter.",
    )
    allowed_values: list[Any] = Field(
        default_factory=list,
        description="Optional list of accepted values when the parameter is constrained.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Technical metadata used by routers, validators, or UI clients.",
    )


class ToolDefinition(BaseModel):
    domain: BusinessDomain = Field(
        ...,
        description="Business domain owning the tool definition.",
    )
    tool_name: str = Field(
        ...,
        min_length=1,
        description="Stable technical name used for tool routing and execution.",
    )
    description: str = Field(
        ...,
        min_length=1,
        description="Business-oriented description of the tool capability.",
    )
    parameters: list[ToolParameter] = Field(
        default_factory=list,
        description="Parameters accepted by the tool calling contract.",
    )
    required_columns: list[str] = Field(
        default_factory=list,
        description="Canonical input columns required to execute the tool.",
    )
    optional_columns: list[str] = Field(
        default_factory=list,
        description="Canonical input columns that can enrich the result when available.",
    )
    supported_kpis: list[str] = Field(
        default_factory=list,
        description="KPI names that the tool can compute or expose.",
    )
    implementation_reference: str = Field(
        ...,
        min_length=1,
        description="Import path or stable reference to the implementation used by executors.",
    )
    status: BusinessToolStatus = Field(
        default="candidate",
        description="Lifecycle status of the tool definition.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Implementation-neutral metadata for cataloging, routing, or observability.",
    )


class BusinessToolInfo(BaseModel):
    domain: BusinessDomain = Field(
        ...,
        description="Business domain where the tool is available.",
    )
    tool_name: str = Field(
        ...,
        min_length=1,
        description="Stable technical name used by the tool router.",
    )
    description: str = Field(
        ...,
        min_length=1,
        description="Clear description of the business question answered by the tool.",
    )
    required_columns: list[str] = Field(
        default_factory=list,
        description="Canonical columns required before the tool can run.",
    )
    optional_columns: list[str] = Field(
        default_factory=list,
        description="Canonical columns that improve tool output when present.",
    )
    supported_kpis: list[str] = Field(
        default_factory=list,
        description="Business KPIs supported by this tool.",
    )
    implementation_reference: str = Field(
        ...,
        min_length=1,
        description="Import path or stable reference to the implementation used by executors.",
    )
    status: BusinessToolStatus = Field(
        default="candidate",
        description="Publication status of the tool in the business catalog.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional catalog metadata independent from any domain implementation.",
    )


class BusinessToolCatalog(BaseModel):
    tools: list[BusinessToolInfo] = Field(
        default_factory=list,
        description="Complete list of business tools exposed by the assistant.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Catalog-level metadata such as version, owner, or refresh timestamp.",
    )


class BusinessKPI(BaseModel):
    domain: BusinessDomain = Field(
        ...,
        description="Business domain to which the KPI applies.",
    )
    name: str = Field(
        ...,
        min_length=1,
        description="Stable KPI name used by tools, prompts, and reporting layers.",
    )
    description: str = Field(
        ...,
        min_length=1,
        description="Business definition of the KPI.",
    )
    required_columns: list[str] = Field(
        default_factory=list,
        description="Canonical columns required to compute the KPI.",
    )
    formula_description: str = Field(
        ...,
        min_length=1,
        description="Human-readable formula or calculation rule for the KPI.",
    )
    status: BusinessToolStatus = Field(
        default="candidate",
        description="Lifecycle status of the KPI definition.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional KPI metadata for governance, lineage, or SQL mapping.",
    )


class BusinessToolResult(BaseModel):
    domain: BusinessDomain = Field(
        ...,
        description="Business domain that produced the result.",
    )
    tool_name: str = Field(
        ...,
        min_length=1,
        description="Tool name that produced the result.",
    )
    success: bool = Field(
        ...,
        description="Indicates whether the tool completed successfully.",
    )
    status: BusinessResultStatus = Field(
        ...,
        description="Normalized execution status for consumers and orchestration layers.",
    )
    data: dict[str, Any] = Field(
        default_factory=dict,
        description="Structured business result returned by the tool.",
    )
    records: list[dict[str, Any]] = Field(
        default_factory=list,
        description="Optional row-oriented result set suitable for SQL Server or tabular outputs.",
    )
    kpis: dict[str, Any] = Field(
        default_factory=dict,
        description="Computed KPI values keyed by their stable KPI names.",
    )
    columns: list[str] = Field(
        default_factory=list,
        description="Output column names when the result contains tabular data.",
    )
    row_count: int | None = Field(
        default=None,
        ge=0,
        description="Number of rows represented in the result when known.",
    )
    missing_columns: list[str] = Field(
        default_factory=list,
        description="Required canonical columns that were unavailable for execution.",
    )
    warnings: list[str] = Field(
        default_factory=list,
        description="Non-blocking issues encountered during execution.",
    )
    error: str | None = Field(
        default=None,
        description="Controlled error message when execution fails.",
    )
    source: str | None = Field(
        default=None,
        description="Data source or execution backend used to produce the result.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Execution metadata such as SQL lineage, filters, mapping version, or trace identifiers.",
    )
