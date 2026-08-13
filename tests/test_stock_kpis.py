import pandas as pd

from app.services.stock_analysis_service import StockAnalysisService
from app.repositories.base_repository import RepositoryDataResult


class FakeStockRepository:
    """
    Repository simulé pour tester uniquement
    la logique métier du service.
    """

    def load_normalized_data(self):
        dataframe = pd.DataFrame(
            {
                "posted_qty": [100],
                "received_qty": [20],
                "deducted_qty": [10],
                "registered_qty": [5],
                "picked_qty": [15],
                "available_physical_stock": [80],
                "total_physical_stock": [120],
                "reserved_physical_stock": [40],
                "posted_value": [1000],
                "physical_value": [500],
            }
        )

        return RepositoryDataResult(
            dataframe=dataframe,
        )


def test_calculate_on_hand_qty():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.calculate_on_hand_qty()

    # 100 + 20 - 10 + 5 - 15 = 100
    assert result == 100


def test_calculate_on_hand_value():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.calculate_on_hand_value()

    # 1000 + 500 = 1500
    assert result == 1500


def test_get_stock_kpis():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.get_stock_kpis()

    assert result["on_hand_qty"] == 100
    assert result["on_hand_value"] == 1500
    assert result["available_stock_qty"] == 80
    assert result["total_physical_stock_qty"] == 120
    assert result["reserved_stock_qty"] == 40
    assert result["reservation_rate"] == 33.33333333333333
    assert result["stock_availability_gap"] == 40
    assert result["available_stock_rate"] == 66.66666666666666
    assert result["blocked_stock_qty"] == 40
    assert result["total_physical_stock"] == 120
    assert result["stock_movement_qty"] == 10
    assert result["picked_ratio"] == 0.125


def test_calculate_available_stock_qty():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.calculate_available_stock_qty()

    assert result == 80


def test_calculate_total_physical_stock():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.calculate_total_physical_stock()

    assert result == 120


def test_calculate_reserved_stock_qty():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.calculate_reserved_stock_qty()

    assert result == 40


def test_calculate_stock_movement_qty():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.calculate_stock_movement_qty()

    assert result == 10


def test_calculate_picked_ratio():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.calculate_picked_ratio()

    assert result == 0.125


def test_get_available_kpis_catalog():

    service = StockAnalysisService(
        repository=FakeStockRepository()
    )

    result = service.get_available_kpis()

    assert "on_hand_qty" in result
    assert "stock_movement_qty" in result
    assert result["picked_ratio"]["unit"] == "percentage"
