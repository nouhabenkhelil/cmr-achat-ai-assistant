from app.services.business_agent_service import BusinessAgentService


def test_agent_discovers_capabilities():

    service = BusinessAgentService()

    result = service.analyze_question("Quels sont mes KPI stock ?")

    assert result["status"] == "ready_for_tool_selection"


def test_agent_select_stock_tool():

    from app.services.tool_selection_service import ToolSelectionService

    selector = ToolSelectionService()

    result = selector.select_tool("Donne moi les KPI stock")

    assert result["tool_name"] == "get_stock_kpis"
def test_agent_select_total_purchase_amount():

    from app.services.tool_selection_service import (
        ToolSelectionService
    )

    selector = ToolSelectionService()


    result = selector.select_tool(
        "Quel est le montant total de mes achats ?"
    )


    assert (
        result["tool_name"]
        ==
        "total_purchase_amount"
    )



def test_agent_select_supplier_ranking():

    from app.services.tool_selection_service import (
        ToolSelectionService
    )

    selector = ToolSelectionService()


    result = selector.select_tool(
        "Quels sont mes fournisseurs principaux ?"
    )


    assert (
        result["tool_name"]
        ==
        "supplier_ranking_by_amount"
    )