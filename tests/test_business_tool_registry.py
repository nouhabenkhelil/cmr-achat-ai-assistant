from app.schemas.business_tool_schema import BusinessDomain
from app.tools.tool_registry import business_tool_registry


def test_business_tool_registry_returns_purchase_tools_by_domain() -> None:
    tools = business_tool_registry.get_tools(BusinessDomain.PURCHASE)
    tool_names = [tool.tool_name for tool in tools]

    assert "total_purchase_amount" in tool_names
    assert "supplier_ranking_by_amount" in tool_names
    assert all(tool.domain == BusinessDomain.PURCHASE for tool in tools)


def test_business_tool_registry_get_tool_returns_metadata_only() -> None:
    tool = business_tool_registry.get_tool("purchase", "purchase_summary")

    assert tool is not None
    assert tool.required_columns == []
    assert "total_purchase_amount" in tool.supported_kpis
    assert tool.implementation_reference.endswith("summarize_purchases")


def test_business_tool_registry_prepares_empty_future_domains() -> None:
    assert business_tool_registry.get_tools(BusinessDomain.SALES) == []
    assert business_tool_registry.get_tools(BusinessDomain.STOCK) == []
    assert business_tool_registry.get_tools(BusinessDomain.PRODUCTION) == []
    assert business_tool_registry.list_domains() == list(BusinessDomain)


def test_business_tool_registry_lists_all_registered_tools_without_data_dependencies() -> None:
    tools = business_tool_registry.list_all_tools()

    assert len(tools) == 5
    assert {tool.domain for tool in tools} == {BusinessDomain.PURCHASE}
