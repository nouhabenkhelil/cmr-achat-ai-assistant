from fastapi.testclient import TestClient

from app.main import app
from app.tools.purchase_tools import get_purchase_tool_catalog


client = TestClient(app)


def test_purchase_tool_catalog_contains_candidate_tools() -> None:
    catalog = get_purchase_tool_catalog()
    tool_names = [tool.name for tool in catalog.tools]

    assert "total_purchase_amount" in tool_names
    assert "supplier_ranking_by_amount" in tool_names
    assert "purchase_summary" in tool_names
    assert {tool.status for tool in catalog.tools} == {"candidate"}


def test_purchase_tool_catalog_route_returns_candidates_without_execution() -> None:
    response = client.get("/api/purchases/tools/catalog")

    assert response.status_code == 200
    payload = response.json()
    tool_names = [tool["name"] for tool in payload["tools"]]
    assert "purchase_orders_by_supplier" in tool_names
    assert all(tool["status"] == "candidate" for tool in payload["tools"])
    assert "rows" not in payload


def test_purchase_tool_catalog_describes_required_logical_columns() -> None:
    response = client.get("/api/purchases/tools/catalog")

    payload = response.json()
    tools = {tool["name"]: tool for tool in payload["tools"]}

    assert tools["supplier_ranking_by_order_count"]["required_logical_columns"] == [
        "supplier_name",
        "purchase_order_id",
    ]
    assert tools["supplier_ranking_by_amount"]["required_logical_columns"] == [
        "supplier_name"
    ]
