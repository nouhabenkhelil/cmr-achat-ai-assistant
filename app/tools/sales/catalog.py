from app.schemas.business_tool_schema import (
    BusinessDomain,
    ToolDefinition,
    ToolParameter,
)

SALES_TOOL_DEFINITIONS: list[ToolDefinition] = [
    ToolDefinition(
        domain=BusinessDomain.SALES,
        tool_name="total_sales_amount",
        description="Calcule le chiffre d'affaires total.",
        required_columns=["line_amount"],
        optional_columns=[],
        supported_kpis=["total_sales_amount"],
        implementation_reference="app.services.sales_analysis_service.SalesAnalysisService.get_total_sales_amount",
        status="available",
    ),

    ToolDefinition(
        domain=BusinessDomain.SALES,
        tool_name="total_quantity_sold",
        description="Calcule la quantité totale vendue.",
        required_columns=["quantity"],
        optional_columns=[],
        supported_kpis=["total_quantity_sold"],
        implementation_reference="app.services.sales_analysis_service.SalesAnalysisService.get_total_quantity_sold",
        status="available",
    ),

    ToolDefinition(
        domain=BusinessDomain.SALES,
        tool_name="top_selling_products",
        description="Classe les produits les plus vendus.",
        required_columns=[
            "item_id",
            "quantity",
        ],
        optional_columns=[],
        supported_kpis=["top_selling_products"],
        implementation_reference="app.services.sales_analysis_service.SalesAnalysisService.get_top_selling_products",
        status="available",
        parameters=[
            ToolParameter(
                name="top_n",
                type="integer",
                required=False,
                description="Nombre maximum de produits.",
            )
        ],
    ),

    ToolDefinition(
        domain=BusinessDomain.SALES,
        tool_name="sales_summary",
        description="Résumé des KPI Vente.",
        required_columns=[],
        optional_columns=[],
        supported_kpis=[],
        implementation_reference="app.services.sales_analysis_service.SalesAnalysisService.get_sales_summary",
        status="available",
    ),

    ToolDefinition(
        domain=BusinessDomain.SALES,
        tool_name="list_sales_kpis",
        description="Liste les KPI disponibles du domaine Vente.",
        required_columns=[],
        optional_columns=[],
        supported_kpis=[],
        implementation_reference="app.services.sales_analysis_service.SalesAnalysisService.get_available_kpis",
        status="available",
    ),
]