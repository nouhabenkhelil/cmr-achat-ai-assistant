import inspect

from app.repositories.base_repository import RepositoryDataResult
from app.repositories.stock_repository import StockRepository
from app.services import stock_analysis_service
from app.services.stock_analysis_service import StockAnalysisService


class InMemoryStockRepository:
    def __init__(self) -> None:
        self.load_normalized_data_call_count = 0

    def load_normalized_data(self) -> RepositoryDataResult:
        self.load_normalized_data_call_count += 1
        return RepositoryDataResult(dataframe=None, metadata={"status": "available"})


def test_stock_analysis_service_can_be_created() -> None:
    service = StockAnalysisService()

    assert isinstance(service.repository, StockRepository)


def test_stock_analysis_service_uses_injected_repository() -> None:
    repository = InMemoryStockRepository()

    service = StockAnalysisService(repository=repository)

    assert service.repository is repository


def test_stock_analysis_service_has_no_available_kpis_yet() -> None:
    service = StockAnalysisService(repository=InMemoryStockRepository())

    assert service.get_available_kpis() == []
    assert service.get_planned_kpis() == ["on_hand_qty", "on_hand_value"]


def test_stock_analysis_service_delegates_data_access_to_repository() -> None:
    repository = InMemoryStockRepository()
    service = StockAnalysisService(repository=repository)

    result = service.load_normalized_stock_data()

    assert repository.load_normalized_data_call_count == 1
    assert result.metadata == {"status": "available"}


def test_stock_analysis_service_does_not_read_csv_directly() -> None:
    source = inspect.getsource(stock_analysis_service)

    assert "read_csv" not in source
    assert "CsvLoader" not in source
    assert "import pandas" not in source
