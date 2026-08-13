from app.services.tool_router import (
    business_tool_router
)

from app.schemas.business_tool_schema import (
    BusinessDomain
)


def test_list_purchase_kpis():

    result = business_tool_router.execute(
        domain=BusinessDomain.PURCHASE,
        tool_name="list_purchase_kpis"
    )


    assert result["tool_name"] == "list_purchase_kpis"

    assert len(result["kpis"]) > 0