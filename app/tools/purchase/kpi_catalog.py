PURCHASE_KPI_CATALOG = [

    {
        "name": "total_purchase_amount",
        "label": "Montant total des achats",
        "description": 
            "Somme globale des montants d'achat.",
        "unit": "currency",
        "required_columns": [
            "total_amount"
        ],
        "service":
            "calculate_total_purchase_amount"
    },


    {
        "name": "purchase_order_count",
        "label": "Nombre de commandes achat",
        "description":
            "Nombre unique de commandes fournisseurs.",
        "unit": "count",
        "required_columns":[
            "purchase_order_id"
        ],
        "service":
            "calculate_purchase_order_count"
    },


    {
        "name": "supplier_count",
        "label": "Nombre fournisseurs",
        "description":
            "Nombre total de fournisseurs actifs.",
        "unit":"count",
        "required_columns":[
            "supplier_name"
        ],
        "service":
            "calculate_supplier_count"
    },


    {
        "name": "purchase_amount_by_supplier",
        "label":
            "Classement fournisseurs par montant",
        "description":
            "Classe les fournisseurs selon le volume d'achat.",
        "unit":
            "currency",
        "required_columns":[
            "supplier_name"
        ],
        "service":
            "rank_suppliers_by_amount"
    }

]