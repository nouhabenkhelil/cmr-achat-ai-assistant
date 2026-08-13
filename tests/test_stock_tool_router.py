from app.schemas.business_tool_schema import BusinessDomain
from app.services.tool_router import BusinessToolRouter


def test_stock_domain_returns_kpis() -> None:
    router = BusinessToolRouter()

    result = router.execute(
        domain="stock",
        action="get_stock_kpis",
    )

    assert "on_hand_qty" in result["kpis"]
    assert "on_hand_value" in result["kpis"]


def test_stock_list_kpis_returns_catalog() -> None:
    router = BusinessToolRouter()

    result = router.execute(
        domain=BusinessDomain.STOCK,
        tool_name="list_stock_kpis",
    )

    assert result["tool_name"] == "list_stock_kpis"
    assert "available_kpis" in result
    assert "on_hand_qty" in result["available_kpis"]
    assert "picked_ratio" in result["available_kpis"]
