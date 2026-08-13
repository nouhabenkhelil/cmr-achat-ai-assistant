from app.schemas.business_tool_schema import (
    BusinessDomain,
    ToolDefinition,
    ToolParameter,
)


STOCK_TOOL_DEFINITIONS: list[ToolDefinition] = [
    ToolDefinition(
        domain=BusinessDomain.STOCK,
        tool_name="get_stock_kpis",
        description=(
            "Retourne les KPI du stock. "
            "Les résultats peuvent être filtrés par Company "
            "et par Entrepôt. "
            "La Company correspond à DATAAREAID et "
            "l'Entrepôt correspond à INVENTDIMID. "
            "La valeur 'all' permet de sélectionner "
            "toutes les valeurs."
        ),
        parameters=[
            ToolParameter(
                name="company",
                description=(
                    "Company à utiliser pour le calcul du stock. "
                    "Correspond à DATAAREAID dans Stock On Hand. "
                    "Utiliser 'all' pour toutes les companies."
                ),
                type="string",
                required=False,
                default="all",
                allowed_values=["all"],
                metadata={
                    "source_column": "DATAAREAID",
                    "canonical_column": "company",
                    "filter_type": "exact_match",
                },
            ),
            ToolParameter(
                name="warehouse",
                description=(
                    "Entrepôt à utiliser pour le calcul du stock. "
                    "Correspond à INVENTDIMID dans Stock On Hand. "
                    "Utiliser 'all' pour tous les entrepôts."
                ),
                type="string",
                required=False,
                default="all",
                allowed_values=["all"],
                metadata={
                    "source_column": "INVENTDIMID",
                    "canonical_column": "inventory_dimension_id",
                    "filter_type": "exact_match",
                },
            ),
        ],
        required_columns=[
            "company",
            "inventory_dimension_id",
        ],
        optional_columns=[
            "available_physical_stock",
            "total_physical_stock",
            "reserved_physical_stock",
            "posted_qty",
            "received_qty",
            "deducted_qty",
            "registered_qty",
            "picked_qty",
            "posted_value",
            "physical_value",
            "item_id",
        ],
        supported_kpis=[
            "on_hand_qty",
            "on_hand_value",
            "available_stock_qty",
            "total_physical_stock",
            "reserved_stock_qty",
            "stock_movement_qty",
            "picked_ratio",
        ],
        implementation_reference=(
            "app.services.stock_analysis_service."
            "StockAnalysisService.get_stock_kpis"
        ),
        status="candidate",
        metadata={
            "filtering": {
                "company": "DATAAREAID",
                "warehouse": "INVENTDIMID",
            },
            "supports_all": True,
        },
    ),
    ToolDefinition(
        domain=BusinessDomain.STOCK,
        tool_name="list_stock_kpis",
        description=(
            "Liste les KPI disponibles du domaine Stock."
        ),
        parameters=[],
        required_columns=[],
        optional_columns=[],
        supported_kpis=[],
        implementation_reference=(
            "app.services.stock_analysis_service."
            "StockAnalysisService.get_available_kpis"
        ),
        status="candidate",
    ),
]