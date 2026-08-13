from app.schemas.business_tool_schema import BusinessDomain


class ToolSelectionService:

    def select_tool(self, question: str):

        q = question.lower()


        # ==========================
        # STOCK
        # ==========================

        if "stock" in q or "inventaire" in q:
            return {
                "domain": BusinessDomain.STOCK,
                "tool_name": "get_stock_kpis",
            }


        # ==========================
        # PURCHASE - KPI montant
        # ==========================

        if (
            "montant" in q
            or "valeur" in q
            or "total achat" in q
            or "montant total" in q
        ):
            return {
                "domain": BusinessDomain.PURCHASE,
                "tool_name": "total_purchase_amount",
            }


        # ==========================
        # PURCHASE - fournisseurs
        # ==========================

        if (
            "fournisseur" in q
            or "fournisseurs" in q
            or "supplier" in q
        ):
            return {
                "domain": BusinessDomain.PURCHASE,
                "tool_name": "supplier_ranking_by_amount",
            }


        # ==========================
        # PURCHASE - résumé global
        # ==========================

        if (
            "achat" in q
            or "commande" in q
            or "résumé" in q
            or "resume" in q
            or "synthèse" in q
            or "synthese" in q
        ):
            return {
                "domain": BusinessDomain.PURCHASE,
                "tool_name": "purchase_summary",
            }


        raise ValueError(
            "Impossible d'identifier le domaine métier."
        )