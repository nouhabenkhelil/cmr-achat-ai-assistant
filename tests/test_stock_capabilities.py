from app.schemas.business_tool_schema import BusinessDomain
from app.tools.tool_registry import business_tool_registry


def test_stock_list_kpis_tool_is_registered():

    tool = business_tool_registry.get_tool(
        BusinessDomain.STOCK,
        "list_stock_kpis",
    )

    assert tool is not None
    assert tool.tool_name == "list_stock_kpis"
