from app.schemas.column_mapping_schema import (
    FeatureAvailability,
    FeatureRequirement,
    LogicalColumn,
    MappingAnalysisResponse,
)


LOGICAL_COLUMN_CANDIDATES = [
    LogicalColumn(
        name="supplier_name",
        description="Concept logique representant le fournisseur associe a un achat.",
    ),
    LogicalColumn(
        name="purchase_order_id",
        description="Concept logique representant un identifiant de commande d'achat.",
    ),
    LogicalColumn(
        name="order_date",
        description="Concept logique representant la date de commande.",
    ),
    LogicalColumn(
        name="delivery_date",
        description="Concept logique representant la date de livraison.",
    ),
    LogicalColumn(
        name="item_reference",
        description="Concept logique representant une reference article.",
    ),
    LogicalColumn(
        name="item_description",
        description="Concept logique representant une description article.",
    ),
    LogicalColumn(
        name="quantity_ordered",
        description="Concept logique representant la quantite commandee.",
    ),
    LogicalColumn(
        name="quantity_received",
        description="Concept logique representant la quantite recue.",
    ),
    LogicalColumn(
        name="unit_price",
        description="Concept logique representant le prix unitaire.",
    ),
    LogicalColumn(
        name="total_amount",
        description="Concept logique representant le montant total d'une ligne ou commande.",
    ),
    LogicalColumn(
        name="currency",
        description="Concept logique representant la devise du montant.",
    ),
    LogicalColumn(
        name="order_status",
        description="Concept logique representant le statut de la commande.",
    ),
]

FEATURE_REQUIREMENTS = [
    FeatureRequirement(
        feature_name="total_purchase_amount",
        description="Calculer un montant total d'achats.",
        alternative_column_groups=[["total_amount"], ["unit_price", "quantity_ordered"]],
    ),
    FeatureRequirement(
        feature_name="supplier_ranking_by_amount",
        description="Classer les fournisseurs selon le montant d'achats.",
        required_columns=["supplier_name"],
        alternative_column_groups=[["total_amount"], ["unit_price", "quantity_ordered"]],
    ),
    FeatureRequirement(
        feature_name="supplier_ranking_by_order_count",
        description="Classer les fournisseurs selon le nombre de commandes.",
        required_columns=["supplier_name", "purchase_order_id"],
    ),
    FeatureRequirement(
        feature_name="purchase_orders_by_supplier",
        description="Lister ou filtrer les commandes par fournisseur.",
        required_columns=["supplier_name", "purchase_order_id"],
    ),
    FeatureRequirement(
        feature_name="purchase_orders_by_period",
        description="Analyser les commandes d'achat par periode.",
        required_columns=["purchase_order_id", "order_date"],
    ),
    FeatureRequirement(
        feature_name="item_purchase_history",
        description="Consulter l'historique d'achat d'un article.",
        required_columns=["item_reference", "order_date"],
    ),
    FeatureRequirement(
        feature_name="average_delivery_delay",
        description="Calculer le delai moyen entre commande et livraison.",
        required_columns=["order_date", "delivery_date"],
    ),
    FeatureRequirement(
        feature_name="late_purchase_orders",
        description="Identifier des commandes potentiellement en retard.",
        required_columns=["purchase_order_id", "order_date", "delivery_date"],
    ),
    FeatureRequirement(
        feature_name="purchase_summary",
        description="Produire un resume general exploitable des achats.",
        required_columns=["purchase_order_id"],
        alternative_column_groups=[["total_amount"], ["unit_price", "quantity_ordered"]],
    ),
]


def get_candidate_logical_columns() -> list[LogicalColumn]:
    return LOGICAL_COLUMN_CANDIDATES


def get_feature_requirements() -> list[FeatureRequirement]:
    return FEATURE_REQUIREMENTS


def analyze_feature_availability(available_logical_columns: list[str]) -> MappingAnalysisResponse:
    available_set = set(available_logical_columns)
    features = [
        _analyze_requirement(requirement=requirement, available_columns=available_set)
        for requirement in FEATURE_REQUIREMENTS
    ]

    return MappingAnalysisResponse(
        available_logical_columns=sorted(available_set),
        features=features,
    )


def _analyze_requirement(
    requirement: FeatureRequirement,
    available_columns: set[str],
) -> FeatureAvailability:
    missing_required_columns = [
        column for column in requirement.required_columns if column not in available_columns
    ]
    satisfied_group = _find_satisfied_group(
        alternative_groups=requirement.alternative_column_groups,
        available_columns=available_columns,
    )
    missing_alternative_columns = _find_missing_alternative_columns(
        alternative_groups=requirement.alternative_column_groups,
        available_columns=available_columns,
    )

    missing_columns = sorted(set(missing_required_columns + missing_alternative_columns))
    is_available = not missing_required_columns and not missing_alternative_columns
    satisfied_by = [
        column
        for column in requirement.required_columns + satisfied_group
        if column in available_columns
    ]

    return FeatureAvailability(
        feature_name=requirement.feature_name,
        is_available=is_available,
        available_columns=sorted(available_columns),
        missing_columns=missing_columns,
        satisfied_by=satisfied_by,
        requirement=requirement,
    )


def _find_satisfied_group(
    alternative_groups: list[list[str]],
    available_columns: set[str],
) -> list[str]:
    for group in alternative_groups:
        if set(group).issubset(available_columns):
            return group
    return []


def _find_missing_alternative_columns(
    alternative_groups: list[list[str]],
    available_columns: set[str],
) -> list[str]:
    if not alternative_groups:
        return []

    best_group = min(
        alternative_groups,
        key=lambda group: len(set(group) - available_columns),
    )
    return [column for column in best_group if column not in available_columns]
