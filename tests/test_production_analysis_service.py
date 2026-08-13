import inspect

from app.repositories.base_repository import RepositoryDataResult
from app.repositories.production_repository import ProductionRepository
from app.services import production_analysis_service
from app.services.production_analysis_service import (
    ProductionAnalysisService,
)


class InMemoryProductionRepository:

    def __init__(self) -> None:
        self.load_normalized_data_call_count = 0

    def load_normalized_data(
        self,
    ) -> RepositoryDataResult:

        self.load_normalized_data_call_count += 1

        return RepositoryDataResult(
            dataframe=None,
            metadata={
                "status": "available",
            },
        )


def test_production_analysis_service_can_be_created() -> None:

    service = ProductionAnalysisService()

    assert isinstance(
        service.repository,
        ProductionRepository,
    )


def test_production_analysis_service_uses_injected_repository() -> None:

    repository = InMemoryProductionRepository()

    service = ProductionAnalysisService(
        repository=repository,
    )

    assert service.repository is repository


def test_production_analysis_service_has_no_available_kpis_yet() -> None:

    service = ProductionAnalysisService(
        repository=InMemoryProductionRepository(),
    )

    assert service.get_available_kpis() == []

    assert service.get_planned_kpis() == [
        "total_produced_quantity",
        "total_error_quantity",
        "production_duration",
    ]


def test_production_analysis_service_delegates_data_access_to_repository() -> None:

    repository = InMemoryProductionRepository()

    service = ProductionAnalysisService(
        repository=repository,
    )

    result = service.load_normalized_production_data()

    assert repository.load_normalized_data_call_count == 1

    assert result.metadata == {
        "status": "available",
    }


def test_production_analysis_service_does_not_read_csv_directly() -> None:

    source = inspect.getsource(
        production_analysis_service,
    )

    assert "read_csv" not in source
    assert "CsvLoader" not in source
    assert "import pandas" not in source