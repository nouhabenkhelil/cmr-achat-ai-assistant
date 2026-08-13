import logging
from typing import Any

from app.repositories.purchase_repository import PurchaseRepository, get_purchase_repository
from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.data_normalization_service import MappingValidationError
from app.services.purchase_analysis_service import MissingRequiredColumnsError
from app.services.simple_intent_service import detect_purchase_intent
from app.services.tool_router import (
    ToolParameterValidationError,
    UnsupportedPurchaseToolError,
    execute_purchase_tool,
)


EXCEL_NOT_AVAILABLE_MESSAGE = (
    "Le fichier Excel Achats n'est pas encore disponible. "
    "Le pipeline de chat est pret, mais l'execution reelle necessite le fichier "
    "et un mapping valide."
)

logger = logging.getLogger(__name__)


class ChatService:
    def __init__(self, purchase_repository: PurchaseRepository | None = None) -> None:
        self._purchase_repository = purchase_repository or get_purchase_repository()

    def answer(self, request: ChatRequest) -> ChatResponse:
        return process_user_question(
            question=request.question,
            mapping=request.mapping,
            sheet_name=request.sheet_name,
            purchase_repository=self._purchase_repository,
        )


def process_user_question(
    question: str,
    mapping: dict[str, str] | None = None,
    sheet_name: str | None = None,
    purchase_repository: PurchaseRepository | None = None,
) -> ChatResponse:
    logger.info(
        "chat_question_received question_length=%s has_mapping=%s has_sheet_name=%s",
        len(question),
        mapping is not None,
        sheet_name is not None,
    )

    intent_detection = detect_purchase_intent(question)
    selected_tool = intent_detection["intent"]
    confidence = intent_detection["confidence"]
    logger.info(
        "chat_intent_detected selected_tool=%s confidence=%s",
        selected_tool,
        confidence,
    )

    if selected_tool == "unknown":
        logger.info("unsupported_question_without_llm confidence=%s", confidence)
        return ChatResponse(
            answer=(
                "Le backend FastAPI est operationnel. "
                "Cette question n'est pas encore supportee dans la version sans LLM. "
                "L'integration Excel sera utilisee lorsqu'une intention Achats connue "
                "et un mapping valide seront fournis."
            ),
            source="simple_intent_rules",
            confidence=confidence,
            selected_tool=None,
            requires_mapping=False,
            data_status="waiting_for_excel_file",
        )

    if not mapping:
        logger.warning("mapping_required selected_tool=%s", selected_tool)
        return ChatResponse(
            answer=(
                "J'ai identifie le tool Achats a utiliser, mais le mapping des colonnes "
                "est requis avant execution."
            ),
            source="mapping_required",
            confidence=confidence,
            selected_tool=selected_tool,
            requires_mapping=True,
            data_status="waiting_for_mapping",
        )

    repository = purchase_repository or get_purchase_repository()

    try:
        dataframe = repository.load_normalized_purchase_dataframe(
            mapping=mapping,
            sheet_name=sheet_name,
        )
        result = execute_purchase_tool(
            tool_name=selected_tool,
            df=dataframe,
        )
    except FileNotFoundError:
        logger.warning("excel_file_not_available selected_tool=%s", selected_tool)
        return ChatResponse(
            answer=EXCEL_NOT_AVAILABLE_MESSAGE,
            source="excel_not_available",
            confidence=confidence,
            selected_tool=selected_tool,
            requires_mapping=False,
            error="excel_not_available",
            data_status="waiting_for_excel_file",
        )
    except MappingValidationError:
        logger.warning("controlled_error type=invalid_mapping selected_tool=%s", selected_tool)
        return ChatResponse(
            answer="Le mapping fourni ne correspond pas aux colonnes du fichier Achats.",
            source="invalid_mapping",
            confidence=confidence,
            selected_tool=selected_tool,
            error="invalid_mapping",
            data_status="invalid_mapping",
        )
    except MissingRequiredColumnsError as error:
        logger.warning(
            "controlled_error type=missing_columns selected_tool=%s missing_columns=%s",
            selected_tool,
            error.missing_columns,
        )
        return ChatResponse(
            answer=(
                "Le tool selectionne ne peut pas etre execute car des colonnes "
                "logiques obligatoires sont manquantes."
            ),
            source="missing_columns",
            confidence=confidence,
            selected_tool=selected_tool,
            error=str(error),
            data_status="missing_columns",
        )
    except (ToolParameterValidationError, UnsupportedPurchaseToolError, ValueError) as error:
        logger.warning(
            "controlled_error type=tool_execution_error selected_tool=%s error_class=%s",
            selected_tool,
            error.__class__.__name__,
        )
        return ChatResponse(
            answer="Le tool Achats n'a pas pu etre execute avec les parametres fournis.",
            source="tool_execution_error",
            confidence=confidence,
            selected_tool=selected_tool,
            error=str(error),
            data_status="tool_execution_error",
        )
    except Exception:
        logger.exception("unexpected_chat_error selected_tool=%s", selected_tool)
        return ChatResponse(
            answer="Une erreur inattendue est survenue pendant le traitement de la question.",
            source="unexpected_error",
            confidence=confidence,
            selected_tool=selected_tool,
            error="unexpected_error",
            data_status="unexpected_error",
        )

    return ChatResponse(
        answer=format_tool_result(selected_tool, result),
        source="tool_router",
        confidence=confidence,
        selected_tool=selected_tool,
        requires_mapping=False,
        data_status="available",
    )


def format_tool_result(tool_name: str, result: dict[str, Any]) -> str:
    if tool_name == "total_purchase_amount":
        total_amount = result.get("total_purchase_amount")
        if total_amount is not None:
            return f"Le montant total des achats est de {total_amount}."

    if tool_name == "supplier_ranking_by_amount":
        items = result.get("items")
        if isinstance(items, list) and items:
            ranking = _format_ranking_items(items, "total_amount")
            return f"Voici les principaux fournisseurs par montant d'achat : {ranking}."

    if tool_name == "supplier_ranking_by_order_count":
        items = result.get("items")
        if isinstance(items, list) and items:
            ranking = _format_ranking_items(items, "order_count")
            return f"Voici les principaux fournisseurs par nombre de commandes : {ranking}."

    if tool_name == "purchase_summary":
        summary = result.get("summary")
        if isinstance(summary, dict):
            return _format_purchase_summary(summary)

    return "Le tool Achats a ete execute et a retourne un resultat structure."


def _format_ranking_items(items: list[dict[str, Any]], metric_key: str) -> str:
    formatted_items = []
    for item in items[:5]:
        supplier_name = item.get("supplier_name", "fournisseur inconnu")
        metric_value = item.get(metric_key, "valeur indisponible")
        formatted_items.append(f"{supplier_name} ({metric_value})")
    return ", ".join(formatted_items)


def _format_purchase_summary(summary: dict[str, Any]) -> str:
    parts = [f"{summary.get('line_count', 0)} lignes analysees"]

    total_amount = summary.get("total_purchase_amount")
    if total_amount is not None:
        parts.append(f"montant total {total_amount}")

    order_count = summary.get("purchase_order_count")
    if order_count is not None:
        parts.append(f"{order_count} commandes")

    supplier_count = summary.get("supplier_count")
    if supplier_count is not None:
        parts.append(f"{supplier_count} fournisseurs")

    return f"Voici une synthese des achats : {', '.join(parts)}."


def get_chat_service() -> ChatService:
    return ChatService()
