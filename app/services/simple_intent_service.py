import unicodedata
from typing import Any


def detect_purchase_intent(question: str) -> dict[str, Any]:
    normalized_question = _normalize_text(question)

    if _contains_any(
        normalized_question,
        [
            ("montant", "total", "achat"),
            ("total", "achat"),
            ("total", "purchase", "amount"),
        ],
    ):
        return _intent("total_purchase_amount")

    if _contains_any(
        normalized_question,
        [
            ("classement", "fournisseur", "nombre", "commande"),
            ("fournisseur", "nombre", "commande"),
            ("supplier", "order", "count"),
            ("suppliers", "order", "count"),
        ],
    ):
        return _intent("supplier_ranking_by_order_count")

    if _contains_any(
        normalized_question,
        [
            ("fournisseur", "principal"),
            ("top", "fournisseur", "montant"),
            ("fournisseur", "montant"),
            ("top", "supplier", "amount"),
            ("top", "suppliers", "amount"),
            ("supplier", "amount"),
            ("suppliers", "amount"),
        ],
    ):
        return _intent("supplier_ranking_by_amount")

    if _contains_any(
        normalized_question,
        [
            ("resume", "achat"),
            ("synthese", "achat"),
            ("purchase", "summary"),
        ],
    ):
        return _intent("purchase_summary")

    return {"intent": "unknown", "confidence": "low"}


def _intent(name: str) -> dict[str, str]:
    return {"intent": name, "confidence": "high"}


def _contains_any(text: str, keyword_groups: list[tuple[str, ...]]) -> bool:
    return any(all(keyword in text for keyword in keywords) for keywords in keyword_groups)


def _normalize_text(value: str) -> str:
    without_accents = unicodedata.normalize("NFKD", value)
    ascii_text = without_accents.encode("ascii", "ignore").decode("ascii")
    return ascii_text.casefold()
