# Catalogue officiel des Business Tools - Couche DATA Supply

## 1. Objectif

Ce document definit le contrat officiel entre la couche DATA et le futur Tool Calling de l'assistant IA Supply.

Un Business Tool est une capacite metier stable qui pourra etre implementee plus tard sous trois formes compatibles :

- une fonction Python ;
- une requete SQL Server ERP ;
- un Tool Calling expose au LLM.

Les Business Tools ne doivent jamais dependre directement des noms physiques des CSV ou des futures tables ERP. Ils consomment uniquement les colonnes logiques definies dans `docs/08_logical_data_model.md` et `docs/09_official_mappings.md`, puis produisent des resultats structures exploitables par le LLM.

Pipeline cible :

```text
Question utilisateur
        |
        v
Detection d'intention
        |
        v
Business Tool
        |
        v
SQL Server ERP
        |
        v
Resultat structure
        |
        v
LLM
        |
        v
Microsoft Teams
```

Validation metier nouvelle : `ACCOUNTNUM` represente le fournisseur. Dans ce document, le parametre et le concept Tool sont nommes `supplier_id`. Il correspond a la colonne logique existante `account_number`, issue de la colonne physique `ACCOUNTNUM`.

## 2. Catalogue Achat

Source logique : domaine Achat.

| Tool Name | Description | Parametres | Colonnes logiques necessaires | KPI utilises | Type de resultat | Priorite | Statut |
|---|---|---|---|---|---|---|---|
| purchase_summary | Synthese Achat globale ou filtree | `date_from`, `date_to`, `supplier_id`, `item_id`, `company`, `currency`, `status` | `line_amount`, `purchase_id`, `purchase_quantity`, `purchase_price`, `currency_code`, `data_area_id`, `purchase_status`, `account_number`, `item_id`, `shipping_date_requested`, `shipping_date_confirmed` | `total_purchase_amount`, `average_purchase_amount`, `purchase_order_count`, `purchase_lines_count`, `total_purchase_quantity` | Objet agrege | MVP | A confirmer |
| total_purchase_amount | Calcul du montant total des achats | `date_from`, `date_to`, `supplier_id`, `item_id`, `company`, `currency`, `status` | `line_amount`, `account_number`, `item_id`, `data_area_id`, `currency_code`, `purchase_status`, `shipping_date_requested`, `shipping_date_confirmed` | `total_purchase_amount` | Valeur numerique + metadata | MVP | A confirmer |
| average_purchase_amount | Calcul du montant moyen par ligne d'achat | `date_from`, `date_to`, `supplier_id`, `item_id`, `company`, `currency`, `status` | `line_amount`, `account_number`, `item_id`, `data_area_id`, `currency_code`, `purchase_status`, `shipping_date_requested`, `shipping_date_confirmed` | `average_purchase_amount` | Valeur numerique + metadata | MVP | A confirmer |
| purchase_order_count | Comptage des commandes d'achat distinctes probables | `date_from`, `date_to`, `supplier_id`, `company`, `status` | `purchase_id`, `account_number`, `data_area_id`, `purchase_status`, `shipping_date_requested`, `shipping_date_confirmed` | `purchase_order_count` | Valeur numerique + metadata | MVP | A confirmer |
| supplier_ranking | Classement des fournisseurs par montant d'achat | `date_from`, `date_to`, `company`, `currency`, `status`, `top_n` | `account_number`, `line_amount`, `data_area_id`, `currency_code`, `purchase_status`, `shipping_date_requested`, `shipping_date_confirmed` | `total_purchase_amount` | Liste agregee top N | MVP | Confirme pour `supplier_id`; calcul a confirmer |
| purchases_by_supplier | Repartition des achats par fournisseur | `date_from`, `date_to`, `company`, `currency`, `status`, `top_n` | `account_number`, `line_amount`, `data_area_id`, `currency_code`, `purchase_status`, `shipping_date_requested`, `shipping_date_confirmed` | `total_purchase_amount`, `purchase_order_count` | Liste agregee | MVP | Confirme pour `supplier_id`; calcul a confirmer |
| purchases_by_period | Repartition des achats par periode | `date_from`, `date_to`, `period_grain`, `supplier_id`, `company`, `currency`, `status` | `shipping_date_requested`, `shipping_date_confirmed`, `line_amount`, `account_number`, `data_area_id`, `currency_code`, `purchase_status` | `total_purchase_amount`, `purchase_lines_count` | Serie temporelle agregee | Version 2 | A confirmer |
| purchases_by_currency | Repartition des achats par devise | `date_from`, `date_to`, `supplier_id`, `company`, `status` | `currency_code`, `line_amount`, `account_number`, `data_area_id`, `purchase_status`, `shipping_date_requested`, `shipping_date_confirmed` | `purchases_by_currency` | Liste agregee | MVP | A confirmer |
| purchases_by_company | Repartition des achats par entite source probable | `date_from`, `date_to`, `supplier_id`, `currency`, `status` | `data_area_id`, `line_amount`, `account_number`, `currency_code`, `purchase_status`, `shipping_date_requested`, `shipping_date_confirmed` | `purchases_by_data_area` | Liste agregee | Version 2 | A confirmer |
| late_purchase_orders | Analyse des commandes d'achat potentiellement en retard | `date_from`, `date_to`, `supplier_id`, `company`, `status`, `top_n` | `purchase_id`, `shipping_date_requested`, `shipping_date_confirmed`, `account_number`, `data_area_id`, `purchase_status` | Aucun KPI confirme ; definition retard a valider | Liste agregee ou compteur | Long terme | A confirmer avec l'encadrante |

Notes Achat :

- `supplier_id` est valide comme concept fournisseur base sur `account_number` / `ACCOUNTNUM`.
- Aucun nom fournisseur lisible n'est disponible dans les colonnes observees.
- `late_purchase_orders` ne doit pas etre implemente tant que la definition officielle du retard n'est pas validee.

## 3. Catalogue Vente

Source logique : domaine Vente.

| Tool Name | Description | Parametres | Colonnes logiques necessaires | KPI utilises | Type de resultat | Priorite | Statut |
|---|---|---|---|---|---|---|---|
| sales_summary | Synthese Vente globale ou filtree | `date_from`, `date_to`, `customer_account`, `item_id`, `company`, `currency`, `status` | `line_amount`, `sales_id`, `quantity_ordered`, `sales_price`, `currency_code`, `data_area_id`, `sales_status`, `customer_account`, `item_id`, `shipping_date_requested`, `shipping_date_confirmed` | `total_sales_amount`, `average_sales_amount`, `sales_order_count`, `sales_lines_count`, `total_sales_quantity_ordered` | Objet agrege | MVP | A confirmer |
| total_sales_amount | Calcul du montant total des ventes | `date_from`, `date_to`, `customer_account`, `item_id`, `company`, `currency`, `status` | `line_amount`, `customer_account`, `item_id`, `data_area_id`, `currency_code`, `sales_status`, `shipping_date_requested`, `shipping_date_confirmed` | `total_sales_amount` | Valeur numerique + metadata | MVP | A confirmer |
| average_sales_amount | Calcul du montant moyen par ligne de vente | `date_from`, `date_to`, `customer_account`, `item_id`, `company`, `currency`, `status` | `line_amount`, `customer_account`, `item_id`, `data_area_id`, `currency_code`, `sales_status`, `shipping_date_requested`, `shipping_date_confirmed` | `average_sales_amount` | Valeur numerique + metadata | MVP | A confirmer |
| sales_order_count | Comptage des commandes ou documents de vente distincts probables | `date_from`, `date_to`, `customer_account`, `company`, `status` | `sales_id`, `customer_account`, `data_area_id`, `sales_status`, `shipping_date_requested`, `shipping_date_confirmed` | `sales_order_count` | Valeur numerique + metadata | MVP | A confirmer |
| sales_by_currency | Repartition des ventes par devise | `date_from`, `date_to`, `customer_account`, `company`, `status` | `currency_code`, `line_amount`, `customer_account`, `data_area_id`, `sales_status`, `shipping_date_requested`, `shipping_date_confirmed` | `sales_by_currency` | Liste agregee | MVP | A confirmer |
| sales_by_status | Repartition des ventes par statut | `date_from`, `date_to`, `customer_account`, `company`, `currency` | `sales_status`, `line_amount`, `customer_account`, `data_area_id`, `currency_code`, `shipping_date_requested`, `shipping_date_confirmed` | `sales_by_status` | Liste agregee | MVP | A confirmer |
| sales_by_customer_account | Repartition des ventes par compte client probable | `date_from`, `date_to`, `company`, `currency`, `status`, `top_n` | `customer_account`, `line_amount`, `data_area_id`, `currency_code`, `sales_status`, `shipping_date_requested`, `shipping_date_confirmed` | `sales_by_customer_account` | Liste agregee top N | Version 2 | A confirmer |
| sales_by_company | Repartition des ventes par entite source probable | `date_from`, `date_to`, `customer_account`, `currency`, `status` | `data_area_id`, `line_amount`, `customer_account`, `currency_code`, `sales_status`, `shipping_date_requested`, `shipping_date_confirmed` | `sales_by_data_area` | Liste agregee | Version 2 | A confirmer |
| sales_by_period | Repartition des ventes par periode | `date_from`, `date_to`, `period_grain`, `customer_account`, `company`, `currency`, `status` | `shipping_date_requested`, `shipping_date_confirmed`, `receipt_date_requested`, `receipt_date_confirmed`, `line_amount`, `customer_account`, `data_area_id`, `currency_code`, `sales_status` | `total_sales_amount`, `sales_lines_count` | Serie temporelle agregee | Version 2 | A confirmer |

Notes Vente :

- Les tools Vente sont compatibles avec les headers valides observes.
- `SALESID` et `SALESID.1` restent a clarifier.
- Les tools bases sur des dates doivent attendre la validation du champ date de reference.

## 4. Catalogue Stock Movements

Source logique : Stock Movements.

| Tool Name | Description | Parametres | Colonnes logiques necessaires | KPI utilises | Type de resultat | Priorite | Statut |
|---|---|---|---|---|---|---|---|
| stock_movements_summary | Synthese des mouvements de stock probables | `date_from`, `date_to`, `item_id`, `company`, `currency`, `status` | `movement_quantity`, `cost_amount_posted`, `cost_amount_physical`, `cost_amount_adjustment`, `item_id`, `company`, `currency_code`, `financial_date`, `physical_date`, `receipt_status`, `issue_status` | `total_movement_quantity`, `total_cost_amount_posted`, `total_cost_amount_physical`, `total_cost_amount_adjustment`, `stock_movement_lines_count` | Objet agrege | Version 2 | A confirmer |
| total_movement_quantity | Calcul de la quantite totale de mouvements | `date_from`, `date_to`, `item_id`, `company`, `status` | `movement_quantity`, `item_id`, `company`, `financial_date`, `physical_date`, `receipt_status`, `issue_status` | `total_movement_quantity` | Valeur numerique + metadata | Version 2 | A confirmer |
| stock_movements_by_item | Repartition des mouvements par article | `date_from`, `date_to`, `company`, `status`, `top_n` | `item_id`, `movement_quantity`, `company`, `financial_date`, `physical_date`, `receipt_status`, `issue_status` | `stock_movements_by_item` | Liste agregee top N | Version 2 | A confirmer |
| stock_movements_by_company | Repartition des mouvements par societe probable | `date_from`, `date_to`, `item_id`, `status` | `company`, `movement_quantity`, `item_id`, `financial_date`, `physical_date`, `receipt_status`, `issue_status` | `stock_movements_by_company` | Liste agregee | Version 2 | A confirmer |
| stock_costs_summary | Synthese des couts de mouvements | `date_from`, `date_to`, `item_id`, `company`, `currency` | `cost_amount_posted`, `cost_amount_physical`, `cost_amount_adjustment`, `currency_code`, `item_id`, `company`, `financial_date`, `physical_date` | `total_cost_amount_posted`, `total_cost_amount_physical`, `total_cost_amount_adjustment` | Objet agrege | Long terme | A confirmer |
| stock_movements_by_status | Repartition des mouvements par statuts de sortie et reception | `date_from`, `date_to`, `item_id`, `company` | `issue_status`, `receipt_status`, `movement_quantity`, `item_id`, `company`, `financial_date`, `physical_date` | `stock_movements_by_receipt_status`, `stock_movements_by_issue_status` | Liste agregee | Long terme | A confirmer |

## 5. Catalogue Stock On Hand

Source logique : Stock On Hand.

Les formules `on_hand_qty` et `on_hand_value` sont validees par l'encadrante et constituent les premiers calculs Stock confirmes.

```text
on_hand_qty =
posted_quantity
+ received_quantity
- deducted_quantity
+ registered_quantity
- picked_quantity
```

```text
on_hand_value =
posted_value
+ physical_value
```

| Tool Name | Description | Parametres | Colonnes logiques necessaires | KPI utilises | Type de resultat | Priorite | Statut |
|---|---|---|---|---|---|---|---|
| inventory_summary | Synthese globale ou filtree du stock disponible | `item_id`, `company`, `currency`, `top_n` | `posted_quantity`, `received_quantity`, `deducted_quantity`, `registered_quantity`, `picked_quantity`, `posted_value`, `physical_value`, `item_id`, `data_area_id`, `accounting_currency` | `on_hand_qty`, `on_hand_value`, `stock_on_hand_lines_count` | Objet agrege | MVP | Confirme pour les formules principales |
| on_hand_qty | Calcul de la quantite On-Hand | `item_id`, `company` | `posted_quantity`, `received_quantity`, `deducted_quantity`, `registered_quantity`, `picked_quantity`, `item_id`, `data_area_id` | `on_hand_qty` | Valeur numerique + metadata | MVP | Confirme par l'encadrante |
| on_hand_value | Calcul de la valeur On-Hand | `item_id`, `company`, `currency` | `posted_value`, `physical_value`, `item_id`, `data_area_id`, `accounting_currency` | `on_hand_value` | Valeur numerique + metadata | MVP | Confirme par l'encadrante |
| inventory_by_item | Repartition On-Hand par article | `company`, `currency`, `top_n` | `item_id`, `posted_quantity`, `received_quantity`, `deducted_quantity`, `registered_quantity`, `picked_quantity`, `posted_value`, `physical_value`, `data_area_id`, `accounting_currency` | `on_hand_qty_by_item`, `on_hand_value_by_item` | Liste agregee top N | MVP | A confirmer |
| inventory_by_company | Repartition On-Hand par entite source probable | `item_id`, `currency`, `top_n` | `data_area_id`, `posted_quantity`, `received_quantity`, `deducted_quantity`, `registered_quantity`, `picked_quantity`, `posted_value`, `physical_value`, `item_id`, `accounting_currency` | `on_hand_qty_by_data_area`, `on_hand_value_by_data_area` | Liste agregee | Version 2 | A confirmer |

## 6. Catalogue Production

Source logique : Production.

Le fichier Production reste a confirmer comme perimetre Stock ou perimetre Production separe. Les tools ci-dessous utilisent uniquement les colonnes disponibles.

| Tool Name | Description | Parametres | Colonnes logiques necessaires | KPI utilises | Type de resultat | Priorite | Statut |
|---|---|---|---|---|---|---|---|
| production_summary | Synthese globale ou filtree de la production probable | `date_from`, `date_to`, `item_id`, `company`, `status` | `amount`, `hours`, `good_quantity`, `error_quantity`, `scheduled_quantity`, `item_id`, `company`, `production_status`, `calculation_date`, `production_start_date`, `production_last_date` | `production_lines_count`, `production_hours`, `total_production_amount`, `good_quantity`, `error_quantity`, `scheduled_quantity` | Objet agrege | Version 2 | A confirmer |
| production_hours | Calcul du total d'heures de production probable | `date_from`, `date_to`, `item_id`, `company`, `status` | `hours`, `item_id`, `company`, `production_status`, `calculation_date`, `production_start_date`, `production_last_date` | `production_hours` | Valeur numerique + metadata | Version 2 | A confirmer |
| production_status | Repartition par statut de production probable | `date_from`, `date_to`, `item_id`, `company` | `production_status`, `good_quantity`, `item_id`, `company`, `calculation_date`, `production_start_date`, `production_last_date` | `production_by_status` | Liste agregee | Long terme | A confirmer |
| production_by_item | Repartition de la production par article | `date_from`, `date_to`, `company`, `status`, `top_n` | `item_id`, `good_quantity`, `company`, `production_status`, `calculation_date`, `production_start_date`, `production_last_date` | `production_by_item` | Liste agregee top N | Version 2 | A confirmer |
| production_errors | Analyse des quantites en erreur | `date_from`, `date_to`, `item_id`, `company`, `status`, `top_n` | `error_quantity`, `good_quantity`, `item_id`, `company`, `production_status`, `calculation_date`, `production_start_date`, `production_last_date` | `error_quantity`, `good_quantity` | Objet agrege ou liste top N | Long terme | A confirmer |

## 7. Parametres standards

Les parametres standards ci-dessous peuvent etre exposes dans les futurs schemas de Tool Calling. Chaque parametre doit etre relie a une colonne logique existante.

| Parametre | Description | Colonnes logiques associees | Domaines | Statut |
|---|---|---|---|---|
| supplier_id | Identifiant fournisseur valide | `account_number` | Achat | Confirme par l'encadrante |
| item_id | Reference article | `item_id` | Achat, Vente, Stock Movements, Stock On Hand, Production | A confirmer pour les relations inter-domaines |
| company | Societe ou entite source probable | `data_area_id`, `company` | Achat, Vente, Stock Movements, Stock On Hand, Production | A confirmer |
| currency | Devise | `currency_code`, `accounting_currency` | Achat, Vente, Stock Movements, Stock On Hand | A confirmer |
| date_from | Debut de periode | `shipping_date_requested`, `shipping_date_confirmed`, `financial_date`, `physical_date`, `calculation_date`, `production_start_date`, `production_last_date` | Achat, Vente, Stock Movements, Production | A confirmer selon le tool |
| date_to | Fin de periode | `shipping_date_requested`, `shipping_date_confirmed`, `financial_date`, `physical_date`, `calculation_date`, `production_start_date`, `production_last_date` | Achat, Vente, Stock Movements, Production | A confirmer selon le tool |
| status | Statut metier | `purchase_status`, `sales_status`, `receipt_status`, `issue_status`, `production_status` | Achat, Vente, Stock Movements, Production | A confirmer selon le domaine |
| top_n | Nombre maximum de groupes retournes | Parametre technique sans colonne directe | Tous les domaines avec classement | A confirmer avec le responsable Backend |
| period_grain | Granularite temporelle | Parametre technique applique aux colonnes date | Achat, Vente, Stock Movements, Production | A confirmer avec le responsable Backend |
| customer_account | Compte client probable | `customer_account` | Vente | A confirmer |

Regles parametres :

- Un parametre ne doit filtrer que des colonnes logiques documentees.
- `top_n` et `period_grain` sont des parametres techniques, pas des colonnes.
- Les filtres de dates doivent toujours preciser quelle colonne date est utilisee par le Tool.

## 8. Classification

### Niveau 1 - MVP

Tools les plus prioritaires, car les colonnes sont disponibles, les resultats sont agreges et l'implementation est directe.

- `inventory_summary` : inclut les formules Stock On Hand confirmees.
- `on_hand_qty` : formule confirmee.
- `on_hand_value` : formule confirmee.
- `inventory_by_item` : derive des formules confirmees, regroupement a valider.
- `purchase_summary` : colonnes disponibles, fournisseur confirme via `supplier_id`.
- `total_purchase_amount` : calcul simple sur `line_amount`.
- `purchase_order_count` : calcul simple sur `purchase_id`, grain a confirmer.
- `supplier_ranking` : rendu possible par validation de `ACCOUNTNUM` comme fournisseur.
- `purchases_by_supplier` : rendu possible par validation de `ACCOUNTNUM` comme fournisseur.
- `sales_summary` : colonnes disponibles, definitions a confirmer.
- `total_sales_amount` : calcul simple sur `line_amount`.
- `sales_order_count` : calcul simple sur `sales_id`, grain a confirmer.

### Niveau 2 - Version 2

Tools calculables mais dependants de validations de dimensions, dates ou regroupements.

- `average_purchase_amount`
- `purchases_by_period`
- `purchases_by_currency`
- `purchases_by_company`
- `average_sales_amount`
- `sales_by_currency`
- `sales_by_status`
- `sales_by_customer_account`
- `sales_by_company`
- `sales_by_period`
- `stock_movements_summary`
- `total_movement_quantity`
- `stock_movements_by_item`
- `stock_movements_by_company`
- `inventory_by_company`
- `production_summary`
- `production_hours`
- `production_by_item`

### Niveau 3 - Long terme

Tools dependants de definitions metier plus complexes, de relations ERP ou de regles encore non validees.

- `late_purchase_orders` : definition du retard a valider.
- `stock_costs_summary` : interpretation des couts a valider.
- `stock_movements_by_status` : statuts a clarifier.
- `production_status` : statut production a clarifier.
- `production_errors` : interpretation des quantites conformes et en erreur a valider.

## 9. Contrat de sortie

Le format de sortie exact sera valide avec le responsable Backend. La structure ci-dessous est une proposition d'architecture pour assurer la compatibilite entre Services, Repositories, Tool Router, Tool Calling et LLM.

```json
{
  "tool_name": "string",
  "status": "success | no_data | validation_error | execution_error",
  "metadata": {
    "domain": "achat | vente | stock_movements | stock_on_hand | production",
    "source": "sql_server | csv",
    "filters": {},
    "logical_columns_used": [],
    "kpis": [],
    "row_count": 0
  },
  "result": {},
  "execution_time_ms": 0
}
```

Principes de sortie :

- `tool_name` identifie le Business Tool execute.
- `status` indique le resultat technique et fonctionnel.
- `metadata` donne le contexte d'execution sans exposer de lignes brutes.
- `result` contient uniquement des valeurs agregees, listes agregees ou objets de synthese.
- `execution_time_ms` permet le suivi technique.

Les Tools ne doivent jamais retourner :

- des lignes CSV completes ;
- des valeurs de cellules non agregees ;
- des donnees sensibles non necessaires ;
- des colonnes physiques brutes comme contrat principal.

## 10. Impact sur l'architecture

Ce document servira directement aux composants suivants :

- Tool Calling : definition des Tools exposables au LLM.
- Tool Router : routage des intentions vers les bons Tools.
- Services : orchestration metier, validation des parametres et formatage des resultats.
- Repositories : execution SQL ou chargement de donnees normalisees.
- Futures requetes SQL : selection, aliasing et aggregation selon les colonnes logiques.
- Prompts LLM : description des capacites disponibles sans exposer les schemas physiques.

Flux d'implementation cible :

```text
Question utilisateur
        |
        v
Intent Service / LLM
        |
        v
Tool Router
        |
        v
Business Tool
        |
        v
Repository SQL Server ERP
        |
        v
Resultat structure
        |
        v
LLM
        |
        v
Microsoft Teams
```

Ce catalogue est coherent avec :

- `docs/08_logical_data_model.md`
- `docs/09_official_mappings.md`
- `docs/10_kpi_catalog.md`

Il constitue le backlog officiel d'implementation des futurs Business Tools de la couche DATA.
