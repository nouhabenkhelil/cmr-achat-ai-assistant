# Modele logique de donnees - Supply AI Assistant

## 1. Introduction

Ce document definit le modele logique de donnees de la couche DATA pour l'assistant IA Supply. Il devient la reference entre les fichiers sources actuels, les futures tables SQL Server ERP, les Business Tools, le Tool Calling et le futur LLM.

Un modele logique est necessaire parce que les noms physiques peuvent changer selon la source : fichier CSV, export ERP, table SQL, vue SQL ou version future du systeme. Les Tools ne doivent donc pas raisonner directement sur des colonnes comme `PURCHID`, `ITEMID` ou `POSTEDQTY`. Ils doivent utiliser des noms logiques stables, documentes et valides.

Le modele logique decouple :

- les fichiers CSV ;
- les futures tables SQL Server ERP ;
- les Business Tools ;
- le Tool Calling ;
- le LLM.

Cette separation permet de changer une source physique sans reecrire les fonctions metier. Seule la couche de mapping physique vers logique doit etre adaptee.

## 2. Architecture

```text
CSV / SQL Server ERP
        |
        v
Mapping physique
        |
        v
Colonnes logiques
        |
        v
Business Tools
        |
        v
Tool Calling
        |
        v
LLM
        |
        v
Microsoft Teams
```

Le flux cible est le suivant :

- Les CSV actuels et les futures tables SQL Server ERP sont des sources physiques.
- Le mapping physique transforme les noms reels en colonnes logiques.
- Les colonnes logiques deviennent le contrat stable consomme par les Business Tools.
- Les Business Tools executent les calculs ou diagnostics autorises.
- Le Tool Calling expose ces Tools au LLM de maniere controlee.
- Le LLM formule une reponse utilisateur sans manipuler directement les donnees brutes.
- Microsoft Teams est le canal conversationnel cible, a integrer plus tard.

## 3. Domaine Achat

Source actuelle : `purchase Stagaire.csv`.

Le fichier Achat dispose d'un header valide. Les colonnes ci-dessous sont les seules colonnes observees dans le nouveau fichier valide. Les definitions metier restent a confirmer colonne par colonne lorsque le sens n'a pas ete officiellement valide.

| Nom logique | Nom physique actuel | Description metier | Type logique | Obligatoire / Optionnel | Statut |
|---|---|---|---|---|---|
| item_id | ITEMID | Reference article probable | string | Obligatoire | A confirmer |
| purchase_quantity | PURCHQTY | Quantite d'achat probable | decimal | Obligatoire | A confirmer |
| purchase_price | PURCHPRICE | Prix d'achat probable | decimal | Obligatoire | A confirmer |
| purchase_unit | PURCHUNIT | Unite d'achat probable | string | Optionnel | A confirmer |
| line_amount | LINEAMOUNT | Montant de ligne probable | decimal | Obligatoire | A confirmer |
| currency_code | CURRENCYCODE | Devise probable | string | Obligatoire | A confirmer |
| data_area_id | DATAAREAID | Entite ou societe source probable | string | Obligatoire | A confirmer |
| quantity_ordered | QTYORDERED | Quantite commandee candidate | decimal | Obligatoire | A confirmer |
| price_unit | PRICEUNIT | Unite ou base de prix candidate | decimal | Obligatoire | A confirmer |
| shipping_date_requested | SHIPPINGDATEREQUESTED | Date de livraison demandee probable | date | Obligatoire | A confirmer |
| shipping_date_confirmed | SHIPPINGDATECONFIRMED | Date de livraison confirmee probable | date | Obligatoire | A confirmer |
| remaining_inventory_physical | REMAININVENTPHYSICAL | Reste physique inventaire probable | decimal | Obligatoire | A confirmer |
| quantity_ordered_secondary | QTYORDERED.1 | Deuxieme colonne liee a la quantite commandee ; signification a confirmer avec l'encadrante | decimal | Obligatoire | A confirmer |
| purchase_status | Purch_status | Statut achat probable | string | Obligatoire | A confirmer |
| purchase_id | PURCHID | Identifiant probable de commande d'achat | string | Obligatoire | A confirmer |
| account_number | ACCOUNTNUM | Compte fournisseur probable ; a confirmer avec l'encadrante | string | Obligatoire | A confirmer |

Points d'attention Achat :

- `ACCOUNTNUM` ne doit pas encore etre considere comme fournisseur confirme.
- `PURCHQTY`, `QTYORDERED` et `QTYORDERED.1` doivent etre clarifies.
- `DATAAREAID` doit etre confirme comme identifiant d'entite ou societe.
- Les colonnes de dates constantes observees doivent etre qualifiees avant tout usage analytique.

## 4. Domaine Vente

Source actuelle : `SALES Stagaire (1).csv`.

Le nouveau fichier Vente remplace l'ancienne version sans header metier valide. Les colonnes `column_1` a `column_18` ne font plus partie du modele logique Vente.

| Nom logique | Nom physique actuel | Description metier | Type logique | Obligatoire / Optionnel | Statut |
|---|---|---|---|---|---|
| item_id | ITEMID | Reference article probable | string | Obligatoire | A confirmer |
| sales_id | SALESID | Identifiant probable de commande ou document de vente | string | Obligatoire | A confirmer |
| sales_id_secondary | SALESID.1 | Deuxieme colonne liee a `SALESID` ; origine a confirmer avec l'encadrante | string | Obligatoire | A confirmer |
| quantity_ordered | QTYORDERED | Quantite commandee probable | decimal | Obligatoire | A confirmer |
| sales_price | SALESPRICE | Prix de vente probable | decimal | Obligatoire | A confirmer |
| currency_code | CURRENCYCODE | Devise probable | string | Obligatoire | A confirmer |
| line_amount | LINEAMOUNT | Montant de ligne probable | decimal | Obligatoire | A confirmer |
| confirmed_delivery | CONFIRMEDDLV | Information de livraison confirmee ; signification a confirmer avec l'encadrante | date | Obligatoire | A confirmer |
| sales_unit | SALESUNIT | Unite de vente probable | string | Obligatoire | A confirmer |
| price_unit | PRICEUNIT | Unite ou base de prix candidate | decimal | Obligatoire | A confirmer |
| customer_account | CUSTACCOUNT | Compte client probable | string | Obligatoire | A confirmer |
| remaining_inventory_physical | REMAININVENTPHYSICAL | Reste physique inventaire probable | integer | Obligatoire | A confirmer |
| shipping_date_requested | SHIPPINGDATEREQUESTED | Date d'expedition demandee probable | date | Obligatoire | A confirmer |
| shipping_date_confirmed | SHIPPINGDATECONFIRMED | Date d'expedition confirmee probable | date | Obligatoire | A confirmer |
| receipt_date_requested | RECEIPTDATEREQUESTED | Date de reception demandee probable | date | Obligatoire | A confirmer |
| receipt_date_confirmed | RECEIPTDATECONFIRMED | Date de reception confirmee probable | date | Obligatoire | A confirmer |
| quantity | QTY | Quantite probable ; difference avec `QTYORDERED` a confirmer avec l'encadrante | integer | Obligatoire | A confirmer |
| sales_status | sales_status | Statut vente probable | string | Obligatoire | A confirmer |
| data_area_id | dataAreaId | Entite ou societe source probable | string | Obligatoire | A confirmer |

Points d'attention Vente :

- `SALESID` et `SALESID.1` doivent etre differencies.
- `QTYORDERED` et `QTY` doivent etre differencies.
- `CONFIRMEDDLV` doit etre defini officiellement.
- Les colonnes de dates constantes observees doivent etre qualifiees avant tout usage analytique.

## 5. Domaine Stock

Le domaine Stock est separe en trois sous-perimetres documentaires :

- Stock Movements ;
- Stock On Hand ;
- Production.

Ces sous-perimetres peuvent etre relies plus tard, mais aucune relation metier ne doit etre consideree comme confirmee sans validation explicite.

### 5.1 Stock Movements

Source actuelle : `Stock Stagiaires.csv`.

Role logique du fichier : mouvements de stock probables. Le rattachement exact au domaine Stock reste a confirmer avec l'encadrante.

| Nom logique | Nom physique actuel | Description metier | Type logique | Obligatoire / Optionnel | Statut |
|---|---|---|---|---|---|
| movement_quantity | QTY | Quantite de mouvement probable | integer | Obligatoire | A confirmer |
| cost_amount_posted | COSTAMOUNTPOSTED | Montant de cout comptabilise probable | decimal | Obligatoire | A confirmer |
| currency_code | CURRENCYCODE | Devise probable | string | Obligatoire | A confirmer |
| financial_date | DATEFINANCIAL | Date financiere probable | date | Obligatoire | A confirmer |
| cost_amount_physical | COSTAMOUNTPHYSICAL | Montant de cout physique probable | decimal | Obligatoire | A confirmer |
| cost_amount_adjustment | COSTAMOUNTADJUSTMENT | Ajustement de cout probable | decimal | Obligatoire | A confirmer |
| company | Company | Societe probable | string | Obligatoire | A confirmer |
| physical_date | DatePhysical | Date physique probable | date | Obligatoire | A confirmer |
| reference_category | REFERENCECATEGORY | Categorie de reference probable | integer | Obligatoire | A confirmer |
| inventory_dimension_id | INVENTDIMID | Identifiant de dimension inventaire probable | string | Obligatoire | A confirmer |
| item_id | ITEMID | Reference article probable | string | Obligatoire | A confirmer |
| issue_status | STATUSISSUE | Statut de sortie probable | integer | Obligatoire | A confirmer |
| invoice_id | INVOICEID | Identifiant facture probable | string | Optionnel | A confirmer |
| receipt_status | STATUSRECEIPT | Statut de reception probable | integer | Obligatoire | A confirmer |
| reference_id | REFERENCEID | Identifiant de reference probable | string | Obligatoire | A confirmer |
| inventory_transaction_id | INVENTTRANSID | Identifiant de transaction inventaire probable | string | Obligatoire | A confirmer |

### 5.2 Stock On Hand

Source actuelle : `Stock On Hand.csv`.

Role logique du fichier : etat de stock disponible probable. Deux regles metier sont confirmees par l'encadrante.

Regle confirmee : On-Hand Qty

```text
on_hand_qty =
posted_quantity
+ received_quantity
- deducted_quantity
+ registered_quantity
- picked_quantity
```

Correspondance physique :

```text
On-Hand Qty =
POSTEDQTY
+ RECEIVED
- DEDUCTED
+ REGISTERED
- PICKED
```

Regle confirmee : On-Hand Value

```text
on_hand_value =
posted_value
+ physical_value
```

Correspondance physique :

```text
On-Hand Value =
POSTEDVALUE
+ PHYSICALVALUE
```

| Nom logique | Nom physique actuel | Description metier | Type logique | Obligatoire / Optionnel | Statut |
|---|---|---|---|---|---|
| data_area_id | DATAAREAID | Entite ou societe source probable | string | Obligatoire | A confirmer |
| item_id | ITEMID | Reference article probable | string | Obligatoire | A confirmer |
| inventory_dimension_id | INVENTDIMID | Identifiant de dimension inventaire probable | string | Obligatoire | A confirmer |
| available_physical_quantity | AVAILPHYSICAL | Quantite physique disponible probable | decimal | Obligatoire | A confirmer |
| physical_value | PHYSICALVALUE | Composant confirme de `on_hand_value` | decimal | Obligatoire | Confirme |
| physical_inventory_quantity | PHYSICALINVENT | Inventaire physique probable | decimal | Obligatoire | A confirmer |
| posted_value | POSTEDVALUE | Composant confirme de `on_hand_value` | decimal | Obligatoire | Confirme |
| posted_quantity | POSTEDQTY | Composant confirme de `on_hand_qty` | decimal | Obligatoire | Confirme |
| received_quantity | RECEIVED | Composant confirme de `on_hand_qty` | decimal | Obligatoire | Confirme |
| deducted_quantity | DEDUCTED | Composant confirme de `on_hand_qty` | decimal | Obligatoire | Confirme |
| registered_quantity | REGISTERED | Composant confirme de `on_hand_qty` | decimal | Obligatoire | Confirme |
| picked_quantity | PICKED | Composant confirme de `on_hand_qty` | decimal | Obligatoire | Confirme |
| reserved_physical_quantity | RESERVPHYSICAL | Reservation physique probable | decimal | Obligatoire | A confirmer |
| ordered_quantity | ORDERED | Quantite commandee probable | decimal | Obligatoire | A confirmer |
| on_order_quantity | ONORDER | Quantite en commande probable | decimal | Obligatoire | A confirmer |
| reserved_ordered_quantity | RESERVORDERED | Reservation commandee probable | decimal | Obligatoire | A confirmer |
| available_ordered_quantity | AVAILORDERED | Quantite commandee disponible probable | decimal | Obligatoire | A confirmer |
| arrived_quantity | ARRIVED | Quantite arrivee probable | decimal | Obligatoire | A confirmer |
| accounting_currency | ACCOUNTINGCURRENCY | Devise comptable probable | string | Obligatoire | A confirmer |

### 5.3 Production

Source actuelle : `Production Stagaires.csv`.

Role logique du fichier : donnees de production probables. Son rattachement au chatbot Stock ou a un perimetre Production separe doit etre confirme avec l'encadrante.

| Nom logique | Nom physique actuel | Description metier | Type logique | Obligatoire / Optionnel | Statut |
|---|---|---|---|---|---|
| amount | AMOUNT | Montant probable | decimal | Obligatoire | A confirmer |
| company | Company | Societe probable | string | Obligatoire | A confirmer |
| calculation_date | DATECALC | Date de calcul probable | date | Obligatoire | A confirmer |
| wip_date | DATEWIP | Date WIP ; signification a confirmer avec l'encadrante | date | Obligatoire | A confirmer |
| hour_price | HOURPRICE | Prix horaire probable | decimal | Obligatoire | A confirmer |
| hours | HOURS | Nombre d'heures probable | decimal | Obligatoire | A confirmer |
| inventory_dimension_id | INVENTDIMID | Identifiant de dimension inventaire probable | string | Optionnel | A confirmer |
| operation_id | OPRID | Identifiant operation probable | string | Obligatoire | A confirmer |
| operation_number | OPRNUM | Numero operation probable | integer | Obligatoire | A confirmer |
| operation_priority | OPRPRIORITY | Priorite operation probable | integer | Obligatoire | A confirmer |
| process_per_quantity | PROCESSPERQTY | Processus ou temps par quantite ; signification a confirmer avec l'encadrante | decimal | Optionnel | A confirmer |
| process_time | PROCESSTIME | Temps de processus probable | decimal | Obligatoire | A confirmer |
| item_id | ITEMID | Reference article probable | string | Obligatoire | A confirmer |
| error_quantity | QTYERROR | Quantite en erreur probable | decimal | Obligatoire | A confirmer |
| price_quantity | QTYPRICE | Quantite prix ; signification a confirmer avec l'encadrante | decimal | Obligatoire | A confirmer |
| good_quantity | QTYGOOD | Quantite conforme probable | decimal | Obligatoire | A confirmer |
| scheduled_quantity | QTYSched | Quantite planifiee probable | decimal | Optionnel | A confirmer |
| to_hours | TOHOURS | Conversion ou total d'heures ; signification a confirmer avec l'encadrante | decimal | Optionnel | A confirmer |
| back_order_status | BackOrderStatus | Statut backorder probable | string | Optionnel | A confirmer |
| production_status | ProdStatus | Statut de production probable | string | Optionnel | A confirmer |
| transaction_reference_id | TransRefId | Identifiant de reference transaction probable | string | Obligatoire | A confirmer |
| production_start_date | ProductionStartDate | Date debut production probable | date | Optionnel | A confirmer |
| production_last_date | ProductionLastDate | Derniere date production probable | date | Optionnel | A confirmer |
| unit_process_time | UnitProcessTime | Temps de processus unitaire probable | decimal | Optionnel | A confirmer |
| scheduled_end | SCHEDEND | Fin planifiee ; signification a confirmer avec l'encadrante | date | Optionnel | A confirmer |
| remaining_inventory_physical | REMAININVENTPHYSICAL | Reste physique inventaire probable | decimal | Optionnel | A confirmer |

## 6. Relations entre domaines

Les relations ci-dessous sont des pistes techniques basees uniquement sur les colonnes observees. Elles ne constituent pas encore des relations metier confirmees.

| Identifiant | Domaines ou fichiers observes | Relation possible | Statut |
|---|---|---|---|
| item_id / ITEMID | Achat, Vente, Stock Movements, Stock On Hand, Production | Peut permettre de rapprocher les lignes par reference article | A confirmer |
| purchase_id / PURCHID | Achat | Identifiant probable de commande d'achat | A confirmer |
| account_number / ACCOUNTNUM | Achat | Compte fournisseur probable ; relation fournisseur non confirmee | A confirmer |
| sales_id / SALESID | Vente | Identifiant probable de commande ou document de vente | A confirmer |
| customer_account / CUSTACCOUNT | Vente | Compte client probable | A confirmer |
| data_area_id / DATAAREAID / dataAreaId | Achat, Vente, Stock On Hand | Peut permettre de rapprocher les donnees par entite ou societe | A confirmer |
| company / Company | Stock Movements, Production | Peut representer une societe ou entite | A confirmer |
| inventory_dimension_id / INVENTDIMID | Stock Movements, Stock On Hand, Production | Peut permettre de rapprocher des dimensions inventaire | A confirmer |
| reference_id / REFERENCEID | Stock Movements | Identifiant de reference probable dans les mouvements de stock | A confirmer |
| transaction_reference_id / TransRefId | Production | Identifiant de reference transaction probable | A confirmer |

Regles de prudence :

- Ne pas deduire une jointure uniquement parce que deux colonnes portent un nom similaire.
- Ne pas joindre Achat, Vente, Stock ou Production sans validation metier.
- Ne pas exposer de lignes ou de valeurs pour justifier une relation.
- Toute relation doit etre documentee comme `A confirmer` tant qu'elle n'est pas validee par l'encadrante.

## 7. Convention de nommage

Les colonnes logiques doivent respecter les conventions suivantes :

- utiliser `snake_case` ;
- utiliser l'anglais ;
- ne pas contenir d'accents ;
- ne pas contenir d'espaces ;
- rester stables dans le temps ;
- decrire le concept metier ou technique sans reprendre aveuglement la casse du fichier source ;
- eviter les abreviations nouvelles si elles ne sont pas deja claires ;
- marquer explicitement les colonnes ambiguës avec un statut `A confirmer`.

Exemples :

- `PURCHID` devient `purchase_id` ;
- `ITEMID` devient `item_id` ;
- `CURRENCYCODE` devient `currency_code` ;
- `POSTEDQTY` devient `posted_quantity` ;
- `TransRefId` devient `transaction_reference_id`.

## 8. Principes d'architecture

Les Business Tools utilisent uniquement les colonnes logiques. Ils ne doivent jamais dependre directement des noms physiques presents dans les CSV ou les futures tables SQL Server ERP.

Les fichiers CSV peuvent evoluer :

- renommage de colonnes ;
- ajout de colonnes ;
- suppression de colonnes ;
- changement de type ;
- changement de casse ;
- correction de headers.

Les futures tables SQL Server ERP pourront aussi evoluer :

- schema different des exports CSV ;
- noms techniques ERP ;
- vues SQL dediees ;
- colonnes derivees ;
- jointures gerees cote base de donnees.

Dans tous les cas, la couche de mapping est responsable de convertir le physique vers le logique. Les Tools doivent recevoir un DataFrame ou un resultat SQL deja normalise, avec les colonnes logiques attendues.

Principes obligatoires :

- ne jamais exposer de lignes completes des CSV ;
- ne jamais exposer de valeurs metier sensibles ;
- ne jamais logger les valeurs de cellules ;
- ne jamais inventer de KPI ;
- ne jamais inventer de relation metier ;
- documenter toute incertitude avec le statut `A confirmer`.

## 9. Conclusion

Ce document est le contrat officiel de la couche DATA pour l'assistant IA Supply.

Il relie :

- DATA ;
- Backend FastAPI ;
- Tool Calling ;
- SQL Server ERP ;
- LLM ;
- Microsoft Teams.

Le modele logique permet de construire des Business Tools robustes, independants des exports CSV et compatibles avec une future alimentation SQL Server ERP. Il protege aussi le projet contre les interpretations prematurees : une colonne, un KPI ou une relation ne deviennent officiels qu'apres validation metier explicite.
