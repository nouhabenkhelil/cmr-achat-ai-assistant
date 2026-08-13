# Catalogue officiel des KPI - Couche DATA Supply

## 1. Objectif

Ce document definit le catalogue officiel des KPI candidats et confirmes qui pourront etre implementes par les futurs Business Tools de l'assistant IA Supply.

Un catalogue KPI est necessaire pour separer clairement :

- les donnees physiques actuelles ;
- les colonnes logiques de la couche DATA ;
- les calculs metier ;
- les futurs Tools exposes au LLM.

Chaque KPI doit etre independant du format CSV. Les fichiers CSV actuels servent de source d'analyse initiale, mais les futurs traitements devront fonctionner aussi avec des tables SQL Server ERP ou des vues SQL. Les KPI sont donc definis a partir des colonnes logiques documentees dans `docs/09_official_mappings.md`, jamais directement a partir des noms physiques des CSV.

Les Business Tools utiliseront ce catalogue comme backlog de developpement. Chaque Tool devra declarer les KPI qu'il calcule, les colonnes logiques necessaires et les validations metier encore requises.

## 2. Domaine Achat

Source logique : domaine Achat, base sur `purchase Stagaire.csv`.

Les KPI ci-dessous sont techniquement supportes par les colonnes observees. Ils restent `A confirmer` tant que les definitions metier, les doublons, les niveaux d'agregation et les colonnes ambiguës n'ont pas ete valides par l'encadrante.

| KPI Name | Description | Colonnes logiques necessaires | Formule de calcul | Business Tool futur | SQL requis plus tard | Statut |
|---|---|---|---|---|---|---|
| total_purchase_amount | Montant total des lignes d'achat | `line_amount` | `sum(line_amount)` | `calculate_total_purchase_amount` | Oui | A confirmer |
| purchase_lines_count | Nombre de lignes d'achat | aucune colonne metier specifique | `count_rows()` | `count_purchase_lines` | Oui | A confirmer |
| purchase_order_count | Nombre de commandes d'achat distinctes probables | `purchase_id` | `count_distinct(purchase_id)` | `count_purchase_orders` | Oui | A confirmer |
| average_purchase_amount | Montant moyen par ligne d'achat | `line_amount` | `avg(line_amount)` | `calculate_average_purchase_amount` | Oui | A confirmer |
| purchases_by_currency | Repartition des achats par devise | `currency_code`, `line_amount` | `group_by(currency_code).sum(line_amount)` | `summarize_purchases_by_currency` | Oui | A confirmer |
| purchases_by_data_area | Repartition des achats par entite source probable | `data_area_id`, `line_amount` | `group_by(data_area_id).sum(line_amount)` | `summarize_purchases_by_data_area` | Oui | A confirmer |
| purchases_by_status | Repartition des achats par statut | `purchase_status`, `line_amount` | `group_by(purchase_status).sum(line_amount)` | `summarize_purchases_by_status` | Oui | A confirmer |
| average_unit_price | Prix d'achat moyen | `purchase_price` | `avg(purchase_price)` | `calculate_average_purchase_price` | Oui | A confirmer |
| total_purchase_quantity | Quantite totale d'achat probable | `purchase_quantity` | `sum(purchase_quantity)` | `calculate_total_purchase_quantity` | Oui | A confirmer |

KPI non retenus pour Achat :

- Aucun KPI fournisseur n'est defini a ce stade.
- `ACCOUNTNUM` reste `account_number` et ne doit pas etre assimile a `supplier_name` sans validation explicite.

## 3. Domaine Vente

Source logique : domaine Vente, base sur `SALES Stagaire (1).csv`.

Les KPI ci-dessous utilisent uniquement les nouveaux headers valides. Les KPI restent `A confirmer` tant que le sens exact de certaines colonnes, notamment `SALESID.1`, `QTY`, `QTYORDERED`, `CONFIRMEDDLV` et `CUSTACCOUNT`, n'est pas valide.

| KPI Name | Description | Colonnes logiques necessaires | Formule de calcul | Business Tool futur | SQL requis plus tard | Statut |
|---|---|---|---|---|---|---|
| total_sales_amount | Montant total des lignes de vente | `line_amount` | `sum(line_amount)` | `calculate_total_sales_amount` | Oui | A confirmer |
| sales_lines_count | Nombre de lignes de vente | aucune colonne metier specifique | `count_rows()` | `count_sales_lines` | Oui | A confirmer |
| sales_order_count | Nombre de commandes ou documents de vente distincts probables | `sales_id` | `count_distinct(sales_id)` | `count_sales_orders` | Oui | A confirmer |
| average_sales_amount | Montant moyen par ligne de vente | `line_amount` | `avg(line_amount)` | `calculate_average_sales_amount` | Oui | A confirmer |
| sales_by_currency | Repartition des ventes par devise | `currency_code`, `line_amount` | `group_by(currency_code).sum(line_amount)` | `summarize_sales_by_currency` | Oui | A confirmer |
| sales_by_status | Repartition des ventes par statut | `sales_status`, `line_amount` | `group_by(sales_status).sum(line_amount)` | `summarize_sales_by_status` | Oui | A confirmer |
| average_sales_price | Prix de vente moyen | `sales_price` | `avg(sales_price)` | `calculate_average_sales_price` | Oui | A confirmer |
| total_sales_quantity_ordered | Quantite commandee totale probable | `quantity_ordered` | `sum(quantity_ordered)` | `calculate_total_sales_quantity_ordered` | Oui | A confirmer |
| sales_by_customer_account | Repartition des ventes par compte client probable | `customer_account`, `line_amount` | `group_by(customer_account).sum(line_amount)` | `summarize_sales_by_customer_account` | Oui | A confirmer |
| sales_by_data_area | Repartition des ventes par entite source probable | `data_area_id`, `line_amount` | `group_by(data_area_id).sum(line_amount)` | `summarize_sales_by_data_area` | Oui | A confirmer |

## 4. Domaine Stock Movements

Source logique : Stock Movements, base sur `Stock Stagiaires.csv`.

Le fichier Stock Movements est documente comme mouvements de stock probables. Les KPI restent `A confirmer` tant que le rattachement exact du fichier et le sens des statuts et references n'ont pas ete valides.

| KPI Name | Description | Colonnes logiques necessaires | Formule de calcul | Business Tool futur | SQL requis plus tard | Statut |
|---|---|---|---|---|---|---|
| stock_movement_lines_count | Nombre de lignes de mouvements de stock | aucune colonne metier specifique | `count_rows()` | `count_stock_movement_lines` | Oui | A confirmer |
| total_movement_quantity | Quantite totale de mouvements probable | `movement_quantity` | `sum(movement_quantity)` | `calculate_total_movement_quantity` | Oui | A confirmer |
| stock_movements_by_item | Quantite de mouvements par article probable | `item_id`, `movement_quantity` | `group_by(item_id).sum(movement_quantity)` | `summarize_stock_movements_by_item` | Oui | A confirmer |
| stock_movements_by_company | Quantite de mouvements par societe probable | `company`, `movement_quantity` | `group_by(company).sum(movement_quantity)` | `summarize_stock_movements_by_company` | Oui | A confirmer |
| total_cost_amount_posted | Montant total de cout comptabilise probable | `cost_amount_posted` | `sum(cost_amount_posted)` | `calculate_total_cost_amount_posted` | Oui | A confirmer |
| total_cost_amount_physical | Montant total de cout physique probable | `cost_amount_physical` | `sum(cost_amount_physical)` | `calculate_total_cost_amount_physical` | Oui | A confirmer |
| total_cost_amount_adjustment | Montant total d'ajustement de cout probable | `cost_amount_adjustment` | `sum(cost_amount_adjustment)` | `calculate_total_cost_amount_adjustment` | Oui | A confirmer |
| stock_movements_by_currency | Repartition des couts de mouvements par devise | `currency_code`, `cost_amount_posted` | `group_by(currency_code).sum(cost_amount_posted)` | `summarize_stock_movements_by_currency` | Oui | A confirmer |
| stock_movements_by_receipt_status | Repartition des mouvements par statut de reception probable | `receipt_status`, `movement_quantity` | `group_by(receipt_status).sum(movement_quantity)` | `summarize_stock_movements_by_receipt_status` | Oui | A confirmer |
| stock_movements_by_issue_status | Repartition des mouvements par statut de sortie probable | `issue_status`, `movement_quantity` | `group_by(issue_status).sum(movement_quantity)` | `summarize_stock_movements_by_issue_status` | Oui | A confirmer |

## 5. Domaine Stock On Hand

Source logique : Stock On Hand, base sur `Stock On Hand.csv`.

Les KPI `on_hand_qty` et `on_hand_value` sont officiellement valides par l'encadrante. Les autres KPI restent prudents et doivent etre valides avant implementation metier.

| KPI Name | Description | Colonnes logiques necessaires | Formule de calcul | Business Tool futur | SQL requis plus tard | Statut |
|---|---|---|---|---|---|---|
| on_hand_qty | Quantite de stock disponible calculee selon la formule validee | `posted_quantity`, `received_quantity`, `deducted_quantity`, `registered_quantity`, `picked_quantity` | `posted_quantity + received_quantity - deducted_quantity + registered_quantity - picked_quantity` | `calculate_on_hand_qty` | Oui | Confirme par l'encadrante |
| on_hand_value | Valeur de stock disponible calculee selon la formule validee | `posted_value`, `physical_value` | `posted_value + physical_value` | `calculate_on_hand_value` | Oui | Confirme par l'encadrante |
| on_hand_qty_by_item | Quantite On-Hand par article probable | `item_id`, `posted_quantity`, `received_quantity`, `deducted_quantity`, `registered_quantity`, `picked_quantity` | `group_by(item_id).sum(posted_quantity + received_quantity - deducted_quantity + registered_quantity - picked_quantity)` | `summarize_on_hand_qty_by_item` | Oui | A confirmer |
| on_hand_value_by_item | Valeur On-Hand par article probable | `item_id`, `posted_value`, `physical_value` | `group_by(item_id).sum(posted_value + physical_value)` | `summarize_on_hand_value_by_item` | Oui | A confirmer |
| on_hand_qty_by_data_area | Quantite On-Hand par entite source probable | `data_area_id`, `posted_quantity`, `received_quantity`, `deducted_quantity`, `registered_quantity`, `picked_quantity` | `group_by(data_area_id).sum(posted_quantity + received_quantity - deducted_quantity + registered_quantity - picked_quantity)` | `summarize_on_hand_qty_by_data_area` | Oui | A confirmer |
| on_hand_value_by_data_area | Valeur On-Hand par entite source probable | `data_area_id`, `posted_value`, `physical_value` | `group_by(data_area_id).sum(posted_value + physical_value)` | `summarize_on_hand_value_by_data_area` | Oui | A confirmer |
| stock_on_hand_lines_count | Nombre de lignes Stock On Hand | aucune colonne metier specifique | `count_rows()` | `count_stock_on_hand_lines` | Oui | A confirmer |

## 6. Domaine Production

Source logique : Production, base sur `Production Stagaires.csv`.

Le fichier Production reste a rattacher officiellement au chatbot Stock ou a un perimetre Production separe. Les KPI ci-dessous sont compatibles avec les colonnes disponibles, mais restent prudents.

| KPI Name | Description | Colonnes logiques necessaires | Formule de calcul | Business Tool futur | SQL requis plus tard | Statut |
|---|---|---|---|---|---|---|
| production_lines_count | Nombre de lignes de production | aucune colonne metier specifique | `count_rows()` | `count_production_lines` | Oui | A confirmer |
| production_hours | Nombre total d'heures de production probable | `hours` | `sum(hours)` | `calculate_production_hours` | Oui | A confirmer |
| average_hour_price | Prix horaire moyen probable | `hour_price` | `avg(hour_price)` | `calculate_average_hour_price` | Oui | A confirmer |
| total_production_amount | Montant total de production probable | `amount` | `sum(amount)` | `calculate_total_production_amount` | Oui | A confirmer |
| good_quantity | Quantite conforme totale probable | `good_quantity` | `sum(good_quantity)` | `calculate_good_quantity` | Oui | A confirmer |
| error_quantity | Quantite en erreur totale probable | `error_quantity` | `sum(error_quantity)` | `calculate_error_quantity` | Oui | A confirmer |
| scheduled_quantity | Quantite planifiee totale probable | `scheduled_quantity` | `sum(scheduled_quantity)` | `calculate_scheduled_quantity` | Oui | A confirmer |
| production_by_status | Repartition de la production par statut probable | `production_status`, `good_quantity` | `group_by(production_status).sum(good_quantity)` | `summarize_production_by_status` | Oui | A confirmer |
| production_by_item | Repartition de la quantite conforme par article probable | `item_id`, `good_quantity` | `group_by(item_id).sum(good_quantity)` | `summarize_production_by_item` | Oui | A confirmer |

## 7. KPI restant bloques

Les KPI ci-dessous ne doivent pas etre implementes tant que les donnees ou validations necessaires ne sont pas disponibles.

| KPI bloque | Raison | Colonne manquante ou ambiguë | Validation necessaire |
|---|---|---|---|
| supplier_ranking | Classement fournisseur impossible sans fournisseur valide | `supplier_name` absent ; `ACCOUNTNUM` non valide comme fournisseur | Confirmer si `ACCOUNTNUM` represente un fournisseur ou fournir une colonne fournisseur officielle |
| purchases_by_supplier | Analyse achats par fournisseur non disponible | `supplier_name` absent ; `ACCOUNTNUM` ambigu | Validation explicite de la colonne fournisseur |
| supplier_purchase_amount | Montant achat par fournisseur non disponible | `supplier_name` absent ; `ACCOUNTNUM` ambigu | Validation explicite de la colonne fournisseur |
| purchase_delivery_delay | Delai achat non defini officiellement | Interpretation des dates `shipping_date_requested` et `shipping_date_confirmed` a confirmer | Confirmer la signification des dates et la formule de delai |
| sales_delivery_delay | Delai vente non defini officiellement | `confirmed_delivery`, `shipping_date_requested`, `shipping_date_confirmed`, `receipt_date_requested`, `receipt_date_confirmed` ambigus | Confirmer la signification des dates et la formule de delai |
| customer_ranking | Classement client possible techniquement mais non valide metier | `customer_account` a confirmer | Confirmer que `CUSTACCOUNT` est bien le compte client a utiliser |
| stock_turnover | Rotation de stock non calculable avec les seules validations actuelles | Formule metier et relation ventes/stock non confirmees | Valider la relation entre ventes, mouvements et stock disponible |
| inventory_valuation_by_accounting_currency | Valorisation par devise comptable non validee | `accounting_currency`, `posted_value`, `physical_value` | Confirmer le role de `ACCOUNTINGCURRENCY` et le niveau d'agregation |
| production_efficiency | Efficacite production non definie officiellement | Formule absente ; relation entre `good_quantity`, `error_quantity`, `hours` non validee | Definir la formule metier avec l'encadrante |
| cross_domain_item_performance | Analyse croisee Achat/Vente/Stock/Production non validee | Relations inter-domaines via `item_id` non confirmees | Valider les relations ERP et les grains d'analyse |

## 8. Priorisation MVP

La priorisation est basee sur la disponibilite des colonnes, le niveau de validation metier et la facilite d'implementation.

### Priorite 1

KPI les plus proches d'une implementation MVP, car les colonnes sont disponibles et les formules sont simples ou validees.

- `on_hand_qty` : confirme par l'encadrante.
- `on_hand_value` : confirme par l'encadrante.
- `purchase_lines_count` : simple comptage technique, a confirmer.
- `sales_lines_count` : simple comptage technique, a confirmer.
- `stock_on_hand_lines_count` : simple comptage technique, a confirmer.
- `stock_movement_lines_count` : simple comptage technique, a confirmer.
- `production_lines_count` : simple comptage technique, a confirmer.

### Priorite 2

KPI calculables avec les colonnes observees, mais necessitant validation du sens metier ou du grain d'analyse.

- `total_purchase_amount`
- `purchase_order_count`
- `average_purchase_amount`
- `purchases_by_currency`
- `purchases_by_data_area`
- `purchases_by_status`
- `total_sales_amount`
- `sales_order_count`
- `average_sales_amount`
- `sales_by_currency`
- `sales_by_status`
- `total_movement_quantity`
- `stock_movements_by_item`
- `on_hand_qty_by_item`
- `on_hand_value_by_item`
- `production_hours`
- `good_quantity`
- `error_quantity`
- `scheduled_quantity`

### Priorite 3

KPI techniquement envisageables mais plus dependants d'une validation metier, d'une relation inter-domaines ou d'un niveau d'agregation.

- `sales_by_customer_account`
- `sales_by_data_area`
- `stock_movements_by_company`
- `stock_movements_by_receipt_status`
- `stock_movements_by_issue_status`
- `production_by_status`
- `production_by_item`
- `on_hand_qty_by_data_area`
- `on_hand_value_by_data_area`

## 9. Impact sur l'architecture

Les KPI de ce catalogue alimenteront directement le flux cible de l'assistant IA Supply :

```text
Business Tools
        |
        v
Tool Calling
        |
        v
SQL
        |
        v
LLM
        |
        v
Microsoft Teams
```

Les Business Tools devront implementer les KPI a partir des colonnes logiques uniquement. Ils ne devront jamais lire directement les noms physiques des fichiers CSV ou des tables ERP.

Le Tool Calling exposera les Business Tools au LLM avec des noms de fonctions et des schemas controles. Le LLM pourra demander un KPI, mais ne devra pas inventer la formule ni choisir lui-meme les colonnes physiques.

La couche SQL devra, plus tard, fournir les colonnes logiques attendues par les KPI. Les requetes SQL Server ERP pourront utiliser des alias ou des vues pour respecter les mappings officiels.

Microsoft Teams sera uniquement le canal de conversation. Les reponses affichees a l'utilisateur devront provenir de KPI calcules par les Tools, jamais d'une interpretation directe des fichiers ou d'une invention du LLM.

Ce catalogue constitue donc le backlog officiel de developpement de la couche DATA pour les futurs Business Tools.
