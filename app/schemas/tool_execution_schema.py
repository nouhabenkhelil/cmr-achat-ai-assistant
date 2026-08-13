from typing import Any

from pydantic import BaseModel, Field

from app.schemas.business_tool_schema import BusinessDomain, BusinessToolResult


class ToolExecutionRequest(BaseModel):
    domain: BusinessDomain | None = Field(
        default=None,
        description="Optional business domain targeted by the tool execution.",
    )
    tool_name: str = Field(
        ...,
        min_length=1,
        description="Stable technical name of the tool to execute.",
    )
    parameters: dict[str, Any] = Field(
        default_factory=dict,
        description="Tool parameters supplied by the caller.",
    )
    mapping: dict[str, str] | None = Field(
        default=None,
        description="Optional logical-to-source column mapping used to prepare the execution dataset.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Optional execution metadata for routing, tracing, filtering, or SQL lineage.",
    )
    sheet_name: str | None = Field(
        default=None,
        description="Backward-compatible worksheet selector for the existing purchase Excel flow.",
    )


class ToolExecutionResponse(BaseModel):
    success: bool = Field(
        ...,
        description="Indicates whether the tool execution completed successfully.",
    )
    tool_name: str = Field(
        ...,
        min_length=1,
        description="Stable technical name of the executed tool.",
    )
    domain: BusinessDomain | None = Field(
        default=None,
        description="Optional business domain that produced the response.",
    )
    result: dict[str, Any] | None = Field(
        default=None,
        description="Backward-compatible result payload returned by existing tools.",
    )
    business_result: BusinessToolResult | None = Field(
        default=None,
        description="Standard multi-domain result payload for future business tools.",
    )
    error: str | None = Field(
        default=None,
        description="Controlled error message when execution fails.",
    )
    missing_columns: list[str] = Field(
        default_factory=list,
        description="Required canonical columns that were unavailable for execution.",
    )
    source: str = Field(
        ...,
        description="Data source or execution backend used to produce the response.",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Execution metadata for observability, routing, or SQL integration.",
    )
