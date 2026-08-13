import pandas as pd
import pytest

from app.schemas.business_tool_schema import BusinessDomain, ToolDefinition
from app.services.purchase_analysis_service import MissingRequiredColumnsError
from app.services.tool_router import (
    BusinessToolRouter,
    UnsupportedBusinessDomainError,
    UnsupportedBusinessToolError,
    ToolParameterValidationError,
    UnsupportedPurchaseToolError,
    execute_purchase_tool,
)
from app.tools.tool_registry import BusinessToolRegistry


def test_execute_total_purchase_amount_success() -> None:
    dataframe = pd.DataFrame({"total_amount": [100, 250.5]})

    result = execute_purchase_tool("total_purchase_amount", dataframe)

    assert result["total_purchase_amount"] == 350.5


def test_execute_supplier_ranking_by_amount_success() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["B", "A", "A"],
            "total_amount": [100, 200, 50],
        }
    )

    result = execute_purchase_tool(
        "supplier_ranking_by_amount",
        dataframe,
        {"top_n": 1},
    )

    assert result["items"] == [{"supplier_name": "A", "total_amount": 250}]
    assert result["returned_count"] == 1


def test_execute_supplier_ranking_by_order_count_success() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["A", "A", "B"],
            "purchase_order_id": ["PO-1", "PO-2", "PO-3"],
        }
    )

    result = execute_purchase_tool("supplier_ranking_by_order_count", dataframe)

    assert result["items"] == [
        {"supplier_name": "A", "order_count": 2},
        {"supplier_name": "B", "order_count": 1},
    ]


def test_execute_unknown_tool_raises_clear_error() -> None:
    dataframe = pd.DataFrame({"total_amount": [100]})

    with pytest.raises(UnsupportedPurchaseToolError, match="non supporte"):
        execute_purchase_tool("unknown_tool", dataframe)


def test_execute_missing_required_column_raises_clear_error() -> None:
    dataframe = pd.DataFrame({"supplier_name": ["A"]})

    with pytest.raises(MissingRequiredColumnsError) as error:
        execute_purchase_tool("total_purchase_amount", dataframe)

    assert error.value.missing_columns == ["unit_price", "quantity_ordered"]


def test_execute_orders_by_supplier_requires_supplier_name() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["A"],
            "purchase_order_id": ["PO-1"],
        }
    )

    with pytest.raises(ToolParameterValidationError, match="supplier_name"):
        execute_purchase_tool("purchase_orders_by_supplier", dataframe)


def test_execute_top_n_is_limited() -> None:
    dataframe = pd.DataFrame(
        {
            "supplier_name": ["A"],
            "total_amount": [100],
        }
    )

    with pytest.raises(ToolParameterValidationError, match="50"):
        execute_purchase_tool(
            "supplier_ranking_by_amount",
            dataframe,
            {"top_n": 51},
        )


def test_business_tool_router_executes_purchase_domain() -> None:
    router = BusinessToolRouter()
    dataframe = pd.DataFrame({"total_amount": [100, 250.5]})

    result = router.execute(BusinessDomain.PURCHASE, "total_purchase_amount", dataframe)

    assert result["total_purchase_amount"] == 350.5


def test_business_tool_router_uses_registry_to_reject_unknown_tool() -> None:
    router = BusinessToolRouter()
    dataframe = pd.DataFrame({"total_amount": [100]})

    with pytest.raises(UnsupportedBusinessToolError, match="purchase"):
        router.execute(BusinessDomain.PURCHASE, "unknown_tool", dataframe)


def test_business_tool_router_rejects_unknown_domain() -> None:
    router = BusinessToolRouter()
    dataframe = pd.DataFrame({"total_amount": [100]})

    with pytest.raises(UnsupportedBusinessDomainError, match="finance"):
        router.execute("finance", "total_purchase_amount", dataframe)


@pytest.mark.parametrize(
    ("domain", "message"),
    [
        (BusinessDomain.SALES, "Vente"),
        (BusinessDomain.STOCK, "Stock"),
        (BusinessDomain.PRODUCTION, "Production"),
    ],
)
def test_business_tool_router_future_domain_executors_are_not_implemented(
    domain: BusinessDomain,
    message: str,
) -> None:
    registry = BusinessToolRegistry()
    registry.register_tool(
        ToolDefinition(
            domain=domain,
            tool_name="future_tool",
            description="Future tool placeholder.",
            required_columns=[],
            optional_columns=[],
            supported_kpis=[],
            implementation_reference="future.executor",
            status="candidate",
        )
    )
    router = BusinessToolRouter(registry=registry)

    with pytest.raises(NotImplementedError, match=message):
        router.execute(domain, "future_tool", pd.DataFrame())
