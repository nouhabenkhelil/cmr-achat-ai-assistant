from fastapi import APIRouter

from app.schemas.purchase_tool_schema import PurchaseToolCatalogResponse
from app.tools.purchase_tools import get_purchase_tool_catalog

router = APIRouter()


@router.get("/purchases/tools/catalog", response_model=PurchaseToolCatalogResponse)
def get_tools_catalog() -> PurchaseToolCatalogResponse:
    return get_purchase_tool_catalog()
