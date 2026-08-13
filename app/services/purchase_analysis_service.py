from collections.abc import Iterable

import pandas as pd


class MissingRequiredColumnsError(ValueError):
    def __init__(self, missing_columns: list[str]) -> None:
        self.missing_columns = missing_columns
        message = f"Colonnes logiques obligatoires manquantes: {', '.join(missing_columns)}"
        super().__init__(message)


def validate_required_columns(df: pd.DataFrame, required_columns: Iterable[str]) -> None:
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise MissingRequiredColumnsError(missing_columns)


def calculate_total_purchase_amount(df: pd.DataFrame) -> float:
    amount_series = _build_amount_series(df)
    return float(amount_series.sum())


def rank_suppliers_by_amount(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    validate_required_columns(df, ["supplier_name"])
    amount_series = _build_amount_series(df)

    ranking = (
        df.assign(total_amount=amount_series)
        .groupby("supplier_name", as_index=False)["total_amount"]
        .sum()
        .sort_values(["total_amount", "supplier_name"], ascending=[False, True])
        .head(top_n)
        .reset_index(drop=True)
    )
    return ranking


def rank_suppliers_by_order_count(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    validate_required_columns(df, ["supplier_name", "purchase_order_id"])

    ranking = (
        df.groupby("supplier_name", as_index=False)["purchase_order_id"]
        .nunique()
        .rename(columns={"purchase_order_id": "order_count"})
        .sort_values(["order_count", "supplier_name"], ascending=[False, True])
        .head(top_n)
        .reset_index(drop=True)
    )
    return ranking


def filter_orders_by_supplier(df: pd.DataFrame, supplier_name: str) -> pd.DataFrame:
    validate_required_columns(df, ["supplier_name"])
    return df.loc[df["supplier_name"] == supplier_name].copy()


def summarize_purchases(df: pd.DataFrame) -> dict[str, float | int | None]:
    summary: dict[str, float | int | None] = {
        "line_count": int(len(df)),
        "total_purchase_amount": None,
        "purchase_order_count": None,
        "supplier_count": None,
    }

    if _has_total_amount(df) or _has_calculable_amount(df):
        summary["total_purchase_amount"] = calculate_total_purchase_amount(df)

    if "purchase_order_id" in df.columns:
        summary["purchase_order_count"] = int(df["purchase_order_id"].nunique())

    if "supplier_name" in df.columns:
        summary["supplier_count"] = int(df["supplier_name"].nunique())

    return summary


def _build_amount_series(df: pd.DataFrame) -> pd.Series:
    if _has_total_amount(df):
        return pd.to_numeric(df["total_amount"], errors="coerce").fillna(0)

    validate_required_columns(df, ["unit_price", "quantity_ordered"])
    unit_price = pd.to_numeric(df["unit_price"], errors="coerce").fillna(0)
    quantity_ordered = pd.to_numeric(df["quantity_ordered"], errors="coerce").fillna(0)
    return unit_price * quantity_ordered


def _has_total_amount(df: pd.DataFrame) -> bool:
    return "total_amount" in df.columns


def _has_calculable_amount(df: pd.DataFrame) -> bool:
    return {"unit_price", "quantity_ordered"}.issubset(df.columns)

def get_available_purchase_kpis():
    from app.tools.purchase.kpi_catalog import PURCHASE_KPI_CATALOG

    return PURCHASE_KPI_CATALOG