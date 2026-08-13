from typing import Any

from app.repositories.base_repository import RepositoryDataResult
from app.repositories.stock_repository import StockRepository


PLANNED_STOCK_KPIS = (
    "on_hand_qty",
    "on_hand_value",
    "available_stock_qty",
    "total_physical_stock",
    "reserved_stock_qty",
    "stock_movement_qty",
    "picked_ratio",
)


STOCK_KPI_CATALOG = {
    "on_hand_qty": {
        "label": "Stock disponible actuel",
        "description": (
            "Quantité physique disponible calculée depuis "
            "les mouvements stock"
        ),
        "unit": "quantity",
    },
    "on_hand_value": {
        "label": "Valeur du stock disponible",
        "description": "Valeur financière totale du stock",
        "unit": "currency",
    },
    "available_stock_qty": {
        "label": "Stock physique disponible",
        "description": (
            "Quantité physique disponible sans réservation"
        ),
        "unit": "quantity",
    },
    "total_physical_stock": {
        "label": "Stock physique total",
        "description": (
            "Quantité totale physique enregistrée"
        ),
        "unit": "quantity",
    },
    "reserved_stock_qty": {
        "label": "Stock réservé",
        "description": (
            "Quantité réservée pour des commandes "
            "ou besoins futurs"
        ),
        "unit": "quantity",
    },
    "stock_movement_qty": {
        "label": "Mouvements de stock",
        "description": (
            "Variation nette issue des entrées et sorties"
        ),
        "unit": "quantity",
    },
    "picked_ratio": {
        "label": "Ratio de picking",
        "description": (
            "Pourcentage du stock déjà prélevé"
        ),
        "unit": "percentage",
    },
}


class StockAnalysisService:
    """
    Service métier du domaine Stock.

    Responsabilités :
    - charger les données Stock normalisées ;
    - filtrer les données par Company et Entrepôt ;
    - calculer les KPI validés ;
    - rester indépendant de la source de données.
    """

    def __init__(
        self,
        repository: StockRepository | None = None,
    ) -> None:
        self.repository = repository or StockRepository()

    # ------------------------------------------------------------------
    # DATA
    # ------------------------------------------------------------------

    def load_normalized_stock_data(self) -> RepositoryDataResult:
        """
        Retourne les données normalisées du domaine Stock.
        """
        return self.repository.load_normalized_data()

    def _filter_stock_dataframe(
        self,
        dataframe: Any,
        company: str = "all",
        warehouse: str = "all",
    ):
        """
        Filtre les données Stock par Company et Entrepôt.

        Company :
            DATAAREAID -> company

        Entrepôt :
            INVENTDIMID -> inventory_dimension_id

        La valeur "all" désactive le filtre correspondant.
        """

        filtered_dataframe = dataframe.copy()

        company = (
            company.strip()
            if isinstance(company, str)
            else "all"
        )

        warehouse = (
            warehouse.strip()
            if isinstance(warehouse, str)
            else "all"
        )

        if (
            company
            and company.lower() != "all"
        ):
            filtered_dataframe = filtered_dataframe[
                filtered_dataframe["company"].astype(str).str.strip()
                == company
            ]

        if (
            warehouse
            and warehouse.lower() != "all"
        ):
            filtered_dataframe = filtered_dataframe[
                filtered_dataframe[
                    "inventory_dimension_id"
                ]
                .astype(str)
                .str.strip()
                == warehouse
            ]

        return filtered_dataframe

    def get_filtered_stock_data(
        self,
        company: str = "all",
        warehouse: str = "all",
    ):
        """
        Retourne les données Stock après application
        des filtres Company et Entrepôt.
        """

        dataframe = self.load_normalized_stock_data().dataframe

        return self._filter_stock_dataframe(
            dataframe=dataframe,
            company=company,
            warehouse=warehouse,
        )

    # ------------------------------------------------------------------
    # KPI HELPERS
    # ------------------------------------------------------------------

    def _safe_column_sum(
        self,
        dataframe: Any,
        column_name: str,
    ) -> float:
        """
        Retourne la somme d'une colonne si elle existe,
        sinon 0.0.
        """

        if column_name not in dataframe.columns:
            return 0.0

        return float(
            dataframe[column_name].sum()
        )

    # ------------------------------------------------------------------
    # KPI
    # ------------------------------------------------------------------

    def calculate_on_hand_qty(
        self,
        dataframe=None,
    ) -> float:
        """
        On-Hand Qty =

        POSTEDQTY
        + RECEIVED
        - DEDUCTED
        + REGISTERED
        - PICKED
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return float(
            self._safe_column_sum(
                dataframe,
                "posted_qty",
            )
            + self._safe_column_sum(
                dataframe,
                "received_qty",
            )
            - self._safe_column_sum(
                dataframe,
                "deducted_qty",
            )
            + self._safe_column_sum(
                dataframe,
                "registered_qty",
            )
            - self._safe_column_sum(
                dataframe,
                "picked_qty",
            )
        )

    def calculate_available_stock_qty(
        self,
        dataframe=None,
    ) -> float:
        """
        Stock physiquement disponible.

        SUM(AVAILPHYSICAL)
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return self._safe_column_sum(
            dataframe,
            "available_physical_stock",
        )

    def calculate_total_physical_stock_qty(
        self,
        dataframe=None,
    ) -> float:
        """
        Stock physique total.

        SUM(PHYSICALINVENT)
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return self._safe_column_sum(
            dataframe,
            "total_physical_stock",
        )

    def calculate_reserved_stock_qty(
        self,
        dataframe=None,
    ) -> float:
        """
        Reserved Stock Qty = RESERVPHYSICAL
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return self._safe_column_sum(
            dataframe,
            "reserved_physical_stock",
        )

    def calculate_reserved_rate(
        self,
        dataframe=None,
    ) -> float:
        """
        Reserved Rate % =
            Reserved Stock / Total Physical Stock * 100
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        total_stock = self.calculate_total_physical_stock_qty(
            dataframe
        )

        if total_stock == 0:
            return 0.0

        reserved_stock = self.calculate_reserved_stock_qty(
            dataframe
        )

        return float(
            (reserved_stock / total_stock) * 100
        )

    def calculate_available_stock_rate(
        self,
        dataframe=None,
    ) -> float:
        """
        Available Stock Rate % =
            Available Stock / Total Physical Stock * 100
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        total_stock = self.calculate_total_physical_stock_qty(
            dataframe
        )

        if total_stock == 0:
            return 0.0

        available_stock = self.calculate_available_stock_qty(
            dataframe
        )

        return float(
            (available_stock / total_stock) * 100
        )

    def calculate_blocked_stock_qty(
        self,
        dataframe=None,
    ) -> float:
        """
        Blocked Stock =
            Total Physical Stock - Available Stock
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        total_stock = self.calculate_total_physical_stock_qty(
            dataframe
        )

        available_stock = self.calculate_available_stock_qty(
            dataframe
        )

        return float(
            total_stock - available_stock
        )

    def calculate_reservation_rate(
        self,
        dataframe=None,
    ) -> float:
        """
        Alias conservé pour compatibilité.
        """

        return self.calculate_reserved_rate(
            dataframe
        )

    def calculate_stock_availability_gap(
        self,
        dataframe=None,
    ) -> float:
        """
        Différence entre stock physique total
        et stock disponible.
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return float(
            self.calculate_total_physical_stock_qty(
                dataframe
            )
            - self.calculate_available_stock_qty(
                dataframe
            )
        )

    def calculate_on_hand_value(
        self,
        dataframe=None,
    ) -> float:
        """
        On-Hand Value =

        POSTEDVALUE
        + PHYSICALVALUE
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return float(
            self._safe_column_sum(
                dataframe,
                "posted_value",
            )
            + self._safe_column_sum(
                dataframe,
                "physical_value",
            )
        )

    def calculate_total_physical_stock(
        self,
        dataframe=None,
    ) -> float:
        """
        Total physique dans l'inventaire.
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return self._safe_column_sum(
            dataframe,
            "total_physical_stock",
        )

    def calculate_stock_movement_qty(
        self,
        dataframe=None,
    ) -> float:
        """
        Mouvement net du stock.

        Entrées - sorties
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        return float(
            self._safe_column_sum(
                dataframe,
                "received_qty",
            )
            - self._safe_column_sum(
                dataframe,
                "deducted_qty",
            )
        )

    def calculate_picked_ratio(
        self,
        dataframe=None,
    ) -> float:
        """
        Ratio de préparation.
        """

        if dataframe is None:
            dataframe = self.get_filtered_stock_data()

        total_stock = self._safe_column_sum(
            dataframe,
            "total_physical_stock",
        )

        if total_stock == 0:
            return 0.0

        return float(
            self._safe_column_sum(
                dataframe,
                "picked_qty",
            )
            / total_stock
        )

    # ------------------------------------------------------------------
    # MAIN KPI METHOD
    # ------------------------------------------------------------------

    def get_stock_kpis(
        self,
        company: str = "all",
        warehouse: str = "all",
    ) -> dict[str, float]:
        """
        Retourne les KPI Stock après application
        des filtres Company et Entrepôt.

        Parameters
        ----------
        company:
            Valeur de DATAAREAID.
            "all" signifie toutes les companies.

        warehouse:
            Valeur de INVENTDIMID.
            "all" signifie tous les entrepôts.
        """

        dataframe = self.get_filtered_stock_data(
            company=company,
            warehouse=warehouse,
        )

        return {
            "on_hand_qty": self.calculate_on_hand_qty(
                dataframe
            ),
            "on_hand_value": self.calculate_on_hand_value(
                dataframe
            ),
            "available_stock_qty": self.calculate_available_stock_qty(
                dataframe
            ),
            "total_physical_stock_qty": (
                self.calculate_total_physical_stock_qty(
                    dataframe
                )
            ),
            "total_physical_stock": (
                self.calculate_total_physical_stock(
                    dataframe
                )
            ),
            "reserved_stock_qty": (
                self.calculate_reserved_stock_qty(
                    dataframe
                )
            ),
            "stock_movement_qty": (
                self.calculate_stock_movement_qty(
                    dataframe
                )
            ),
            "picked_ratio": self.calculate_picked_ratio(
                dataframe
            ),
            "reserved_rate": self.calculate_reserved_rate(
                dataframe
            ),
            "available_stock_rate": (
                self.calculate_available_stock_rate(
                    dataframe
                )
            ),
            "blocked_stock_qty": (
                self.calculate_blocked_stock_qty(
                    dataframe
                )
            ),
            "reservation_rate": (
                self.calculate_reservation_rate(
                    dataframe
                )
            ),
            "stock_availability_gap": (
                self.calculate_stock_availability_gap(
                    dataframe
                )
            ),
        }

    # ------------------------------------------------------------------
    # CATALOGUE KPI
    # ------------------------------------------------------------------

    def get_planned_kpis(self) -> list[str]:
        """
        KPI prévus dans la roadmap.
        """

        return list(PLANNED_STOCK_KPIS)

    def get_available_kpis(self) -> list[str]:
        """
        KPI Stock actuellement disponibles.
        """

        return list(STOCK_KPI_CATALOG.keys())