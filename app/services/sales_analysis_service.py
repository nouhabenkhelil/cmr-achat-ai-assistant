from __future__ import annotations

import pandas as pd

from app.repositories.sales_repository import SalesRepository
from app.services.sales_metrics import (
    calculate_average_sales_price,
    calculate_total_quantity_sold,
    calculate_total_sales_amount,
    count_customers,
    count_sales_orders,
    top_selling_products,
)


SALES_KPI_CATALOG = {
    "total_sales_amount": {
        "label": "Chiffre d'affaires",
        "description": "Somme des montants de vente.",
        "unit": "currency",
    },
    "total_quantity_sold": {
        "label": "Quantité vendue",
        "description": "Somme des quantités vendues.",
        "unit": "quantity",
    },
    "average_sales_price": {
        "label": "Prix moyen",
        "description": "Prix moyen de vente.",
        "unit": "currency",
    },
    "sales_order_count": {
        "label": "Nombre de commandes",
        "description": "Nombre de commandes de vente distinctes.",
        "unit": "count",
    },
    "customer_count": {
        "label": "Nombre de clients",
        "description": "Nombre de clients distincts.",
        "unit": "count",
    },
    "top_selling_products": {
        "label": "Top produits",
        "description": "Produits les plus vendus.",
        "unit": "ranking",
    },
}


class SalesAnalysisService:
    """
    Service métier du domaine Vente.
    """

    def __init__(
        self,
        repository: SalesRepository | None = None,
    ) -> None:
        self.repository = repository or SalesRepository()

    # ------------------------------------------------------------------
    # DATA
    # ------------------------------------------------------------------

    def get_sales_data(self) -> pd.DataFrame:
        """
        Charge les données normalisées du domaine Vente.
        """
        return self.repository.load_normalized_dataframe()

    # ------------------------------------------------------------------
    # KPI
    # ------------------------------------------------------------------

    def get_total_sales_amount(self) -> float:
        return calculate_total_sales_amount(
            self.get_sales_data()
        )

    def get_total_quantity_sold(self) -> float:
        return calculate_total_quantity_sold(
            self.get_sales_data()
        )

    def get_average_sales_price(self) -> float:
        return calculate_average_sales_price(
            self.get_sales_data()
        )

    def get_sales_order_count(self) -> int:
        return count_sales_orders(
            self.get_sales_data()
        )

    def get_customer_count(self) -> int:
        return count_customers(
            self.get_sales_data()
        )

    def get_top_selling_products(
        self,
        top_n: int = 10,
    ) -> pd.DataFrame:
        return top_selling_products(
            self.get_sales_data(),
            top_n=top_n,
        )

    def get_sales_summary(self) -> dict:
        """
        Résumé global des KPI Vente.
        """
        return {
            "total_sales_amount": self.get_total_sales_amount(),
            "total_quantity_sold": self.get_total_quantity_sold(),
            "average_sales_price": self.get_average_sales_price(),
            "sales_order_count": self.get_sales_order_count(),
            "customer_count": self.get_customer_count(),
        }

    # ------------------------------------------------------------------
    # Catalogue KPI
    # ------------------------------------------------------------------

    def get_available_kpis(self) -> dict:
        """
        Retourne le catalogue des KPI disponibles.
        """
        return SALES_KPI_CATALOG