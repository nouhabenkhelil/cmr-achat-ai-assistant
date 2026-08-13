import pandas as pd

from app.services.business_agent_service import (
    BusinessAgentService
)


def test_full_purchase_agent_flow_total_amount():

    df = pd.DataFrame(
        {
            "total_amount": [
                1000,
                2000,
                3000
            ]
        }
    )


    agent = BusinessAgentService()


    result = agent.execute_question(
        question="Quel est le montant total de mes achats ?",
        dataframe=df,
    )


    # Vérification sélection tool

    assert (
        result["selected_tool"]["tool_name"]
        ==
        "total_purchase_amount"
    )


    # Vérification résultat KPI

    assert (
        result["result"]["total_purchase_amount"]
        ==
        6000
    )
def test_full_purchase_agent_flow_supplier_ranking():

    df = pd.DataFrame(
        {
            "supplier_name": [
                "Supplier A",
                "Supplier A",
                "Supplier B"
            ],
            "total_amount": [
                1000,
                2000,
                500
            ]
        }
    )


    agent = BusinessAgentService()


    result = agent.execute_question(
        question="Quels sont mes fournisseurs principaux ?",
        dataframe=df,
    )


    assert (
        result["selected_tool"]["tool_name"]
        ==
        "supplier_ranking_by_amount"
    )


    items = result["result"]["items"]


    assert (
        items[0]["supplier_name"]
        ==
        "Supplier A"
    )


    assert (
        items[0]["total_amount"]
        ==
        3000
    )