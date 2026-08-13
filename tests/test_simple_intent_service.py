from app.services.simple_intent_service import detect_purchase_intent


def test_detect_total_purchase_amount_in_french() -> None:
    intent = detect_purchase_intent("Quel est le montant total des achats ?")

    assert intent == {"intent": "total_purchase_amount", "confidence": "high"}


def test_detect_total_purchase_amount_in_english() -> None:
    intent = detect_purchase_intent("total purchase amount")

    assert intent == {"intent": "total_purchase_amount", "confidence": "high"}


def test_detect_supplier_ranking_by_amount() -> None:
    intent = detect_purchase_intent("top fournisseurs par montant")

    assert intent == {"intent": "supplier_ranking_by_amount", "confidence": "high"}


def test_detect_supplier_ranking_by_order_count() -> None:
    intent = detect_purchase_intent("classement fournisseurs par nombre de commandes")

    assert intent == {
        "intent": "supplier_ranking_by_order_count",
        "confidence": "high",
    }


def test_detect_purchase_summary() -> None:
    intent = detect_purchase_intent("resume des achats")

    assert intent == {"intent": "purchase_summary", "confidence": "high"}


def test_detect_unknown_for_unsupported_question() -> None:
    intent = detect_purchase_intent("Peux-tu rediger un email au service juridique ?")

    assert intent == {"intent": "unknown", "confidence": "low"}
