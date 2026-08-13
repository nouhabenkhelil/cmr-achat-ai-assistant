from app.schemas.business_tool_schema import BusinessDomain, ToolDefinition


PURCHASE_TOOL_DEFINITIONS = [
    ToolDefinition(
        domain=BusinessDomain.PURCHASE,
        tool_name="total_purchase_amount",
        description="Calcule le KPI métier montant total des achats.",
        required_columns=[],
        optional_columns=["total_amount", "unit_price", "quantity_ordered", "currency"],
        supported_kpis=["total_purchase_amount"],
        implementation_reference=(
            "app.services.purchase_analysis_service.calculate_total_purchase_amount"
        ),
        status="candidate",
    ),
    ToolDefinition(
        domain=BusinessDomain.PURCHASE,
        tool_name="supplier_ranking_by_amount",
        description="Classe les fournisseurs par montant d'achat agrege.",
        required_columns=["supplier_name"],
        optional_columns=["total_amount", "unit_price", "quantity_ordered", "currency"],
        supported_kpis=["purchase_amount_by_supplier"],
        implementation_reference="app.services.purchase_analysis_service.rank_suppliers_by_amount",
        status="candidate",
    ),
    ToolDefinition(
        domain=BusinessDomain.PURCHASE,
        tool_name="supplier_ranking_by_order_count",
        description="Classe les fournisseurs par nombre de commandes d'achat.",
        required_columns=["supplier_name", "purchase_order_id"],
        optional_columns=[],
        supported_kpis=["purchase_order_count_by_supplier"],
        implementation_reference=(
            "app.services.purchase_analysis_service.rank_suppliers_by_order_count"
        ),
        status="candidate",
    ),
    ToolDefinition(
        domain=BusinessDomain.PURCHASE,
        tool_name="purchase_orders_by_supplier",
        description="Filtre les commandes associees a un fournisseur logique donne.",
        required_columns=["supplier_name"],
        optional_columns=["purchase_order_id", "order_status"],
        supported_kpis=[],
        implementation_reference="app.services.purchase_analysis_service.filter_orders_by_supplier",
        status="candidate",
    ),
    ToolDefinition(
    domain=BusinessDomain.PURCHASE,
    tool_name="purchase_summary",
    description="Retourne un résumé global des achats.",
    required_columns=[],
    optional_columns=[
        "total_amount",
        "purchase_order_id",
        "supplier_name",
        "unit_price",
        "quantity_ordered",
    ],
    supported_kpis=[
        "total_purchase_amount",
        "purchase_order_count",
        "supplier_count",
    ],
    implementation_reference=(
        "app.services.purchase_analysis_service.summarize_purchases"
    ),
    status="candidate",
),
    ToolDefinition(
    domain=BusinessDomain.PURCHASE,

    tool_name="list_purchase_kpis",

    description=
        "Retourne le catalogue des KPI achats disponibles.",

    required_columns=[],

    optional_columns=[],

    supported_kpis=[
        "total_purchase_amount",
        "purchase_order_count",
        "supplier_count"
    ],

    implementation_reference=
        "app.services.purchase_analysis_service.get_available_purchase_kpis",

    status="available",
    ),
]
