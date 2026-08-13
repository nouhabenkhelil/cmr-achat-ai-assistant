import pandas as pd


class PurchaseKPIService:


    def calculate_total_purchase_amount(
        self,
        df: pd.DataFrame
    ) -> float:

        return float(
            df["total_amount"].sum()
        )


    def calculate_purchase_order_count(
        self,
        df: pd.DataFrame
    ) -> int:

        return int(
            df["purchase_order_id"].nunique()
        )


    def calculate_supplier_count(
        self,
        df: pd.DataFrame
    ) -> int:

        return int(
            df["supplier_name"].nunique()
        )