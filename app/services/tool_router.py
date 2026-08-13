import logging
from typing import Any

import pandas as pd

from app.schemas.business_tool_schema import BusinessDomain
from app.services.purchase_analysis_service import (
    MissingRequiredColumnsError,
    calculate_total_purchase_amount,
    filter_orders_by_supplier,
    get_available_purchase_kpis,
    rank_suppliers_by_amount,
    rank_suppliers_by_order_count,
    summarize_purchases,
    validate_required_columns,
)
from app.services.stock_analysis_service import StockAnalysisService
from app.tools.tool_registry import BusinessToolRegistry, business_tool_registry


DEFAULT_TOP_N = 5
MAX_TOP_N = 50

AVAILABLE_DOMAINS = [
    BusinessDomain.PURCHASE.value,
    BusinessDomain.SALES.value,
    BusinessDomain.STOCK.value,
    BusinessDomain.PRODUCTION.value,
]


logger = logging.getLogger(__name__)


class UnsupportedBusinessDomainError(ValueError):
    pass


class UnsupportedBusinessToolError(ValueError):
    pass


class UnsupportedPurchaseToolError(UnsupportedBusinessToolError):
    pass


class ToolParameterValidationError(ValueError):
    pass


class PurchaseToolExecutor:
    domain = BusinessDomain.PURCHASE

    def execute(
        self,
        tool_name: str,
        dataframe: pd.DataFrame,
        parameters: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        logger.info("tool_execution_started domain=%s tool_name=%s", self.domain.value, tool_name)

        try:
            ensure_purchase_tool_supported(tool_name)

            params = parameters or {}
            work_df = dataframe.copy(deep=True)

            if tool_name == "total_purchase_amount":
                _validate_amount_columns(work_df)
                total_amount = calculate_total_purchase_amount(work_df)
                result = {
                    "tool_name": tool_name,
                    "total_purchase_amount": total_amount,
                }
                logger.info(
                    "tool_execution_completed domain=%s tool_name=%s",
                    self.domain.value,
                    tool_name,
                )
                return result

            if tool_name == "supplier_ranking_by_amount":
                top_n = _validate_top_n(params.get("top_n", DEFAULT_TOP_N))
                validate_required_columns(work_df, ["supplier_name"])
                _validate_amount_columns(work_df)
                ranking = rank_suppliers_by_amount(work_df, top_n=top_n)
                result = {
                    "tool_name": tool_name,
                    "top_n": top_n,
                    "items": _dataframe_to_records(ranking),
                    "returned_count": int(len(ranking.index)),
                }
                logger.info(
                    "tool_execution_completed domain=%s tool_name=%s",
                    self.domain.value,
                    tool_name,
                )
                return result

            if tool_name == "supplier_ranking_by_order_count":
                top_n = _validate_top_n(params.get("top_n", DEFAULT_TOP_N))
                validate_required_columns(
                    work_df,
                    ["supplier_name", "purchase_order_id"],
                )

                ranking = rank_suppliers_by_order_count(
                    work_df,
                    top_n=top_n,
                )

                result = {
                    "tool_name": tool_name,
                    "top_n": top_n,
                    "items": _dataframe_to_records(ranking),
                    "returned_count": int(len(ranking.index)),
                }

                logger.info(
                    "tool_execution_completed domain=%s tool_name=%s",
                    self.domain.value,
                    tool_name,
                )

                return result

            if tool_name == "purchase_orders_by_supplier":
                top_n = _validate_top_n(params.get("top_n", DEFAULT_TOP_N))
                supplier_name = params.get("supplier_name")
                if not isinstance(supplier_name, str) or not supplier_name.strip():
                    logger.warning(
                        "invalid_parameter tool_name=%s parameter=supplier_name reason=missing",
                        tool_name,
                    )
                    raise ToolParameterValidationError(
                        "Le parametre supplier_name est obligatoire pour ce tool."
                    )
                validate_required_columns(work_df, ["supplier_name"])
                filtered = filter_orders_by_supplier(work_df, supplier_name.strip())
                limited = filtered.head(top_n)
                result = {
                    "tool_name": tool_name,
                    "supplier_name": supplier_name.strip(),
                    "top_n": top_n,
                    "total_matching_rows": int(len(filtered.index)),
                    "returned_count": int(len(limited.index)),
                    "items": _dataframe_to_records(limited),
                }
                logger.info(
                    "tool_execution_completed domain=%s tool_name=%s",
                    self.domain.value,
                    tool_name,
                )
                return result

            if tool_name == "purchase_summary":
                summary = summarize_purchases(work_df)
                result = {
                    "tool_name": tool_name,
                    "summary": summary,
                }
                logger.info(
                    "tool_execution_completed domain=%s tool_name=%s",
                    self.domain.value,
                    tool_name,
                )
                return result

            if tool_name == "list_purchase_kpis":
                return {
                    "tool_name": tool_name,
                    "kpis": get_available_purchase_kpis(),
                }

            raise UnsupportedPurchaseToolError(f"Tool Achats non supporte: {tool_name}.")
        except MissingRequiredColumnsError as error:
            logger.warning(
                "tool_execution_failed domain=%s tool_name=%s "
                "reason=missing_columns missing_columns=%s",
                self.domain.value,
                tool_name,
                error.missing_columns,
            )
            raise
        except ToolParameterValidationError:
            logger.warning(
                "tool_execution_failed domain=%s tool_name=%s reason=invalid_parameter",
                self.domain.value,
                tool_name,
            )
            raise
        except UnsupportedPurchaseToolError:
            logger.warning(
                "tool_execution_failed domain=%s tool_name=%s reason=unsupported_tool",
                self.domain.value,
                tool_name,
            )
            raise
        except Exception:
            logger.exception(
                "tool_execution_failed domain=%s tool_name=%s reason=unexpected_error",
                self.domain.value,
                tool_name,
            )
            raise


class SalesToolExecutor:
    domain = BusinessDomain.SALES

    def execute(
        self,
        tool_name: str,
        dataframe: pd.DataFrame,
        parameters: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError("Les Business Tools Vente ne sont pas encore implementes.")


class StockToolExecutor:
    domain = BusinessDomain.STOCK

    def __init__(self) -> None:
        self.service = StockAnalysisService()

    def execute(
        self,
        tool_name: str,
        dataframe: pd.DataFrame,
        parameters: dict[str, Any] | None = None,
    ) -> dict[str, Any]:

        params = parameters or {}

        if tool_name == "get_stock_kpis":
            company = params.get("company", "all")
            warehouse = params.get("warehouse", "all")

            if not isinstance(company, str):
                raise ToolParameterValidationError(
                    "Le paramètre company doit être une chaîne."
                )

            if not isinstance(warehouse, str):
                raise ToolParameterValidationError(
                    "Le paramètre warehouse doit être une chaîne."
                )

            company = company.strip() or "all"
            warehouse = warehouse.strip() or "all"

            result = self.service.get_stock_kpis(
                company=company,
                warehouse=warehouse,
            )

            return {
                "tool_name": tool_name,
                "domain": "stock",
                "filters": {
                    "company": company,
                    "warehouse": warehouse,
                },
                "kpis": result,
            }

        if tool_name == "list_stock_kpis":
            return {
                "tool_name": tool_name,
                "domain": "stock",
                "available_kpis": (
                    self.service.get_available_kpis()
                ),
            }

        raise NotImplementedError(
            f"Business Tool Stock non supporté : {tool_name}"
        )


class ProductionToolExecutor:
    domain = BusinessDomain.PRODUCTION

    def execute(
        self,
        tool_name: str,
        dataframe: pd.DataFrame,
        parameters: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError("Les Business Tools Production ne sont pas encore implementes.")


class BusinessToolRouter:
    def __init__(self, registry: BusinessToolRegistry = business_tool_registry) -> None:
        self.registry = registry
        self.services = {
            BusinessDomain.PURCHASE: PurchaseToolExecutor(),
            BusinessDomain.SALES: SalesToolExecutor(),
            BusinessDomain.STOCK: StockToolExecutor(),
            BusinessDomain.PRODUCTION: ProductionToolExecutor(),
        }
        self._executors = self.services

    def execute(
        self,
        domain: BusinessDomain | str,
        tool_name: str | None = None,
        dataframe: pd.DataFrame | None = None,
        parameters: dict[str, Any] | None = None,
        action: str | None = None,
    ) -> dict[str, Any]:
        normalized_domain = self._normalize_domain(domain)
        resolved_tool_name = tool_name or action
        if resolved_tool_name is None:
            raise ToolParameterValidationError("Un nom de tool ou une action est requis.")

        self._ensure_tool_registered(normalized_domain, resolved_tool_name)
        executor = self._executors.get(normalized_domain)

        if executor is None:
            raise UnsupportedBusinessDomainError(
                f"Domaine metier non supporte: {normalized_domain.value}."
            )

        resolved_dataframe = dataframe if dataframe is not None else pd.DataFrame()
        return executor.execute(resolved_tool_name, resolved_dataframe, parameters)

    @staticmethod
    def _normalize_domain(domain: BusinessDomain | str) -> BusinessDomain:
        try:
            return domain if isinstance(domain, BusinessDomain) else BusinessDomain(domain)
        except ValueError as error:
            raise UnsupportedBusinessDomainError(
                f"Domaine metier non supporte: {domain}."
            ) from error

    def _ensure_tool_registered(self, domain: BusinessDomain, tool_name: str) -> None:
        if self.registry.get_tool(domain, tool_name) is None:
            logger.warning(
                "tool_execution_failed domain=%s tool_name=%s reason=unsupported_tool",
                domain.value,
                tool_name,
            )
            raise UnsupportedBusinessToolError(
                f"Tool non supporte pour le domaine {domain.value}: {tool_name}."
            )


business_tool_router = BusinessToolRouter()


def execute_purchase_tool(
    tool_name: str,
    df: pd.DataFrame,
    parameters: dict[str, Any] | None = None,
) -> dict[str, Any]:
    try:
        return business_tool_router.execute(
            domain=BusinessDomain.PURCHASE,
            tool_name=tool_name,
            dataframe=df,
            parameters=parameters,
        )
    except UnsupportedBusinessToolError as error:
        raise UnsupportedPurchaseToolError(f"Tool Achats non supporte: {tool_name}.") from error


def ensure_purchase_tool_supported(tool_name: str) -> None:
    if business_tool_registry.get_tool(BusinessDomain.PURCHASE, tool_name) is None:
        logger.warning("tool_execution_failed tool_name=%s reason=unsupported_tool", tool_name)
        raise UnsupportedPurchaseToolError(f"Tool Achats non supporte: {tool_name}.")


def _validate_top_n(value: Any) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        logger.warning("invalid_parameter parameter=top_n reason=not_positive_integer")
        raise ToolParameterValidationError("Le parametre top_n doit etre un entier positif.")
    if value < 1:
        logger.warning("invalid_parameter parameter=top_n reason=not_positive_integer")
        raise ToolParameterValidationError("Le parametre top_n doit etre un entier positif.")
    if value > MAX_TOP_N:
        logger.warning("invalid_parameter parameter=top_n reason=above_max")
        raise ToolParameterValidationError(
            f"Le parametre top_n ne peut pas depasser {MAX_TOP_N}."
        )
    return value


def _validate_amount_columns(df: pd.DataFrame) -> None:
    if "total_amount" in df.columns:
        return

    validate_required_columns(df, ["unit_price", "quantity_ordered"])


def _dataframe_to_records(df: pd.DataFrame) -> list[dict[str, Any]]:
    safe_df = df.where(pd.notnull(df), None)
    return safe_df.to_dict(orient="records")


class ToolRouter(BusinessToolRouter):
    def route(self, question: str) -> None:
        raise NotImplementedError("Le routage des outils sera defini apres l'analyse des donnees.")