# Documentation API

## GET /api/health

Retourne l'etat du backend.

## POST /api/chat

Recoit une question utilisateur et utilise temporairement des regles deterministes sans LLM pour detecter une intention Achats simple. Si une intention connue est detectee, le backend demande un mapping ou execute le Tool Router lorsque le mapping et le fichier Excel sont disponibles.

Body avec question seulement:

```json
{
  "question": "Quel est le montant total des achats ?"
}
```

Body avec question et mapping:

```json
{
  "question": "Quels sont les fournisseurs principaux ?",
  "mapping": {
    "supplier_name": "Nom fournisseur",
    "total_amount": "Montant"
  },
  "sheet_name": "Achats"
}
```

Exemple de reponse si le mapping est absent:

```json
{
  "answer": "J'ai identifie le tool Achats a utiliser, mais le mapping des colonnes est requis avant execution.",
  "source": "mapping_required",
  "confidence": "high",
  "selected_tool": "total_purchase_amount",
  "requires_mapping": true,
  "error": null,
  "backend_status": "operational",
  "data_status": "waiting_for_mapping"
}
```

Exemple de reponse si le fichier Excel est absent:

```json
{
  "answer": "Le fichier Excel Achats n'est pas encore disponible. Le pipeline de chat est pret, mais l'execution reelle necessite le fichier et un mapping valide.",
  "source": "excel_not_available",
  "confidence": "high",
  "selected_tool": "total_purchase_amount",
  "requires_mapping": false,
  "error": "excel_not_available",
  "backend_status": "operational",
  "data_status": "waiting_for_excel_file"
}
```

Exemple de reponse si la question est inconnue:

```json
{
  "answer": "Le backend FastAPI est operationnel. Cette question n'est pas encore supportee dans la version sans LLM. L'integration Excel sera utilisee lorsqu'une intention Achats connue et un mapping valide seront fournis.",
  "source": "simple_intent_rules",
  "confidence": "low",
  "selected_tool": null,
  "requires_mapping": false,
  "error": null,
  "backend_status": "operational",
  "data_status": "waiting_for_excel_file"
}
```

## POST /api/purchases/tools/execute

Execute un tool Achats explicitement demande, sans intervention du LLM. Le backend charge le fichier Excel configure, applique le mapping fourni pour obtenir les colonnes logiques, valide le tool et ses parametres, puis retourne un resultat structure.

Body attendu:

```json
{
  "tool_name": "supplier_ranking_by_amount",
  "parameters": {
    "top_n": 5
  },
  "mapping": {
    "supplier_name": "Nom fournisseur",
    "total_amount": "Montant"
  },
  "sheet_name": "Achats"
}
```

Exemple de reponse succes conceptuelle:

```json
{
  "success": true,
  "tool_name": "supplier_ranking_by_amount",
  "result": {
    "tool_name": "supplier_ranking_by_amount",
    "top_n": 5,
    "items": [
      {
        "supplier_name": "Fournisseur A",
        "total_amount": 12500.0
      }
    ],
    "returned_count": 1
  },
  "error": null,
  "missing_columns": [],
  "source": "excel"
}
```

Erreur si le fichier Excel Achats n'est pas disponible:

```json
{
  "success": false,
  "tool_name": "total_purchase_amount",
  "result": null,
  "error": "Le fichier Excel Achats n'est pas encore disponible.",
  "missing_columns": [],
  "source": "excel_not_available"
}
```

Erreur si le mapping est absent:

```json
{
  "success": false,
  "tool_name": "total_purchase_amount",
  "result": null,
  "error": "Le mapping est requis pour executer un tool sur les donnees Achats.",
  "missing_columns": [],
  "source": "mapping_required"
}
```

Erreur si le tool est inconnu:

```json
{
  "success": false,
  "tool_name": "unknown_tool",
  "result": null,
  "error": "Tool Achats non supporte: unknown_tool.",
  "missing_columns": [],
  "source": "unsupported_tool"
}
```
