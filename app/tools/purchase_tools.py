from app.schemas.purchase_tool_schema import PurchaseToolCatalogResponse, PurchaseToolInfo
from app.tools.purchase.catalog import PURCHASE_TOOL_DEFINITIONS


PURCHASE_TOOL_CATALOG = [
    PurchaseToolInfo(
        name=tool.tool_name,
        description=tool.description,
        required_logical_columns=tool.required_columns,
        optional_logical_columns=tool.optional_columns,
        status=tool.status,
    )
    for tool in PURCHASE_TOOL_DEFINITIONS
]


def get_purchase_tool_catalog() -> PurchaseToolCatalogResponse:
    return PurchaseToolCatalogResponse(tools=PURCHASE_TOOL_CATALOG)
