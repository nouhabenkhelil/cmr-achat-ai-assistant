from app.services.business_capability_service import BusinessCapabilityService


def test_business_capabilities_returns_domains():

    service = BusinessCapabilityService()

    result = service.get_available_capabilities()

    assert "domains" in result
    assert "tools" in result


def test_stock_tools_are_discovered():

    service = BusinessCapabilityService()

    result = service.get_available_capabilities()

    tools = result["tools"]

    names = [
        tool["tool_name"]
        for tool in tools
    ]

    assert "list_stock_kpis" in names
    assert "get_stock_kpis" in names
