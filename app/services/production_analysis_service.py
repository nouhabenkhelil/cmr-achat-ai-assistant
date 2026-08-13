from app.repositories.base_repository import RepositoryDataResult
from app.repositories.production_repository import ProductionRepository


PLANNED_PRODUCTION_KPIS = (
    "total_produced_quantity",
    "total_error_quantity",
    "production_duration",
)


class ProductionAnalysisService:
    """
    Service métier du domaine Production.

    Responsabilités :
    - récupérer les données Production normalisées ;
    - préparer les futurs KPI Production ;
    - rester indépendant de la source de données.

    Ce service ne contient volontairement
    aucun calcul métier pour le moment.
    """

    def __init__(
        self,
        repository: ProductionRepository | None = None,
    ) -> None:
        self.repository = repository or ProductionRepository()

    def load_normalized_production_data(
        self,
    ) -> RepositoryDataResult:
        """
        Retourne les données Production normalisées.

        Aucun calcul KPI n'est effectué ici.
        """

        return self.repository.load_normalized_data()

    def get_planned_kpis(
        self,
    ) -> list[str]:
        """
        KPI prévus dans la roadmap.
        """

        return list(PLANNED_PRODUCTION_KPIS)

    def get_available_kpis(
        self,
    ) -> list[str]:
        """
        Aucun KPI n'est encore implémenté.
        """

        return []