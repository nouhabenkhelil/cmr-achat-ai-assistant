# Mappings officiels - Couche DATA Supply

## 1. Objectif

Ce document definit les mappings officiels entre les colonnes physiques observees dans les fichiers sources actuels et les colonnes logiques utilisees par la couche DATA de l'assistant IA Supply.

Un mapping est necessaire parce que les fichiers CSV actuels ne sont qu'une representation physique temporaire des donnees. Les futures tables SQL Server ERP pourront utiliser d'autres noms de colonnes, d'autres conventions de casse, des vues techniques ou des schemas differents.

Les Business Tools ne doivent jamais dependre directement des noms physiques. Un Tool ne doit pas connaitre `PURCHID`, `SALESID`, `POSTEDQTY` ou `ITEMID` comme dependance directe. Il doit consommer uniquement les noms logiques stables, comme `purchase_id`, `sales_id`, `posted_quantity` ou `item_id`.

Ce document sert donc de contrat officiel avant :

- le developpement des Business Tools ;
- la generation des futures requetes SQL ;
- l'exposition des fonctions via Tool Calling ;
- la construction des prompts LLM.

## 2. Principes generaux

Une colonne logique represente un concept metier ou technique stable. Elle ne depend pas d'un fichier CSV particulier.

Plusieurs colonnes physiques pourront un jour pointer vers la meme colonne logique selon les exports, les tables SQL, les vues SQL ou les versions ERP. Par exemple, une colonne logique comme `data_area_id` peut provenir d'un nom physique different selon le domaine.

Le mapping est la seule couche autorisee a connaitre les noms physiques des colonnes. Les autres couches doivent consommer uniquement les noms logiques.

Les Business Tools utilisent uniquement les colonnes logiques. Si un fichier ou une table change de structure, le mapping doit etre ajuste sans modifier la logique metier du Tool.

Tout element incertain reste marque `A confirmer avec l'encadrante`. Aucune relation, colonne ou KPI n'est deduit automatiquement a partir d'un nom de colonne.

## 3. Mapping officiel - Achat

Source CSV actuelle : `purchase Stagaire.csv`.

| Nom physique | Nom logique | Description metier | Source | Statut |
|---|---|---|---|---|
| ITEMID | item_id | Reference article probable | CSV Achat | A confirmer avec l'encadrante |
| PURCHQTY | purchase_quantity | Quantite d'achat probable | CSV Achat | A confirmer avec l'encadrante |
| PURCHPRICE | purchase_price | Prix d'achat probable | CSV Achat | A confirmer avec l'encadrante |
| PURCHUNIT | purchase_unit | Unite d'achat probable | CSV Achat | A confirmer avec l'encadrante |
| LINEAMOUNT | line_amount | Montant de ligne probable | CSV Achat | A confirmer avec l'encadrante |
| CURRENCYCODE | currency_code | Devise probable | CSV Achat | A confirmer avec l'encadrante |
| DATAAREAID | data_area_id | Entite ou societe source probable | CSV Achat | A confirmer avec l'encadrante |
| QTYORDERED | quantity_ordered | Quantite commandee candidate | CSV Achat | A confirmer avec l'encadrante |
| PRICEUNIT | price_unit | Unite ou base de prix candidate | CSV Achat | A confirmer avec l'encadrante |
| SHIPPINGDATEREQUESTED | shipping_date_requested | Date de livraison demandee probable | CSV Achat | A confirmer avec l'encadrante |
| SHIPPINGDATECONFIRMED | shipping_date_confirmed | Date de livraison confirmee probable | CSV Achat | A confirmer avec l'encadrante |
| REMAININVENTPHYSICAL | remaining_inventory_physical | Reste physique inventaire probable | CSV Achat | A confirmer avec l'encadrante |
| QTYORDERED.1 | quantity_ordered_secondary | Deuxieme colonne liee a la quantite commandee ; signification a confirmer | CSV Achat | A confirmer avec l'encadrante |
| Purch_status | purchase_status | Statut achat probable | CSV Achat | A confirmer avec l'encadrante |
| PURCHID | purchase_id | Identifiant probable de commande d'achat | CSV Achat | A confirmer avec l'encadrante |
| ACCOUNTNUM | account_number | Compte fournisseur probable ; ne pas transformer en `supplier_name` sans validation explicite | CSV Achat | A confirmer avec l'encadrante |

Notes Achat :

- `ACCOUNTNUM` ne doit pas etre mappe vers `supplier_name` tant que l'encadrante n'a pas valide explicitement cette interpretation.
- `PURCHQTY`, `QTYORDERED` et `QTYORDERED.1` restent a differencier.
- `DATAAREAID` reste a confirmer comme entite, societe ou autre identifiant organisationnel.

## 4. Mapping officiel - Vente

Source CSV actuelle : `SALES Stagaire (1).csv`.

| Nom physique | Nom logique | Description metier | Source | Statut |
|---|---|---|---|---|
| ITEMID | item_id | Reference article probable | CSV Vente | A confirmer avec l'encadrante |
| SALESID | sales_id | Identifiant probable de commande ou document de vente | CSV Vente | A confirmer avec l'encadrante |
| SALESID.1 | sales_id_secondary | Deuxieme colonne liee a `SALESID` ; origine a confirmer | CSV Vente | A confirmer avec l'encadrante |
| QTYORDERED | quantity_ordered | Quantite commandee probable | CSV Vente | A confirmer avec l'encadrante |
| SALESPRICE | sales_price | Prix de vente probable | CSV Vente | A confirmer avec l'encadrante |
| CURRENCYCODE | currency_code | Devise probable | CSV Vente | A confirmer avec l'encadrante |
| LINEAMOUNT | line_amount | Montant de ligne probable | CSV Vente | A confirmer avec l'encadrante |
| CONFIRMEDDLV | confirmed_delivery | Information de livraison confirmee ; signification a confirmer | CSV Vente | A confirmer avec l'encadrante |
| SALESUNIT | sales_unit | Unite de vente probable | CSV Vente | A confirmer avec l'encadrante |
| PRICEUNIT | price_unit | Unite ou base de prix candidate | CSV Vente | A confirmer avec l'encadrante |
| CUSTACCOUNT | customer_account | Compte client probable | CSV Vente | A confirmer avec l'encadrante |
| REMAININVENTPHYSICAL | remaining_inventory_physical | Reste physique inventaire probable | CSV Vente | A confirmer avec l'encadrante |
| SHIPPINGDATEREQUESTED | shipping_date_requested | Date d'expedition demandee probable | CSV Vente | A confirmer avec l'encadrante |
| SHIPPINGDATECONFIRMED | shipping_date_confirmed | Date d'expedition confirmee probable | CSV Vente | A confirmer avec l'encadrante |
| RECEIPTDATEREQUESTED | receipt_date_requested | Date de reception demandee probable | CSV Vente | A confirmer avec l'encadrante |
| RECEIPTDATECONFIRMED | receipt_date_confirmed | Date de reception confirmee probable | CSV Vente | A confirmer avec l'encadrante |
| QTY | quantity | Quantite probable ; difference avec `QTYORDERED` a confirmer | CSV Vente | A confirmer avec l'encadrante |
| sales_status | sales_status | Statut vente probable | CSV Vente | A confirmer avec l'encadrante |
| dataAreaId | data_area_id | Entite ou societe source probable | CSV Vente | A confirmer avec l'encadrante |

Notes Vente :

- `SALESID` et `SALESID.1` ne doivent pas etre fusionnes sans validation.
- `QTYORDERED` et `QTY` ne doivent pas etre utilises comme equivalents sans validation.
- `CONFIRMEDDLV` doit etre defini officiellement avant tout usage metier.

## 5. Mapping officiel - Stock Movements

Source CSV actuelle : `Stock Stagiaires.csv`.

| Nom physique | Nom logique | Description metier | Source | Statut |
|---|---|---|---|---|
| QTY | movement_quantity | Quantite de mouvement probable | CSV Stock Movements | A confirmer avec l'encadrante |
| COSTAMOUNTPOSTED | cost_amount_posted | Montant de cout comptabilise probable | CSV Stock Movements | A confirmer avec l'encadrante |
| CURRENCYCODE | currency_code | Devise probable | CSV Stock Movements | A confirmer avec l'encadrante |
| DATEFINANCIAL | financial_date | Date financiere probable | CSV Stock Movements | A confirmer avec l'encadrante |
| COSTAMOUNTPHYSICAL | cost_amount_physical | Montant de cout physique probable | CSV Stock Movements | A confirmer avec l'encadrante |
| COSTAMOUNTADJUSTMENT | cost_amount_adjustment | Ajustement de cout probable | CSV Stock Movements | A confirmer avec l'encadrante |
| Company | company | Societe probable | CSV Stock Movements | A confirmer avec l'encadrante |
| DatePhysical | physical_date | Date physique probable | CSV Stock Movements | A confirmer avec l'encadrante |
| REFERENCECATEGORY | reference_category | Categorie de reference probable | CSV Stock Movements | A confirmer avec l'encadrante |
| INVENTDIMID | inventory_dimension_id | Identifiant de dimension inventaire probable | CSV Stock Movements | A confirmer avec l'encadrante |
| ITEMID | item_id | Reference article probable | CSV Stock Movements | A confirmer avec l'encadrante |
| STATUSISSUE | issue_status | Statut de sortie probable | CSV Stock Movements | A confirmer avec l'encadrante |
| INVOICEID | invoice_id | Identifiant facture probable | CSV Stock Movements | A confirmer avec l'encadrante |
| STATUSRECEIPT | receipt_status | Statut de reception probable | CSV Stock Movements | A confirmer avec l'encadrante |
| REFERENCEID | reference_id | Identifiant de reference probable | CSV Stock Movements | A confirmer avec l'encadrante |
| INVENTTRANSID | inventory_transaction_id | Identifiant de transaction inventaire probable | CSV Stock Movements | A confirmer avec l'encadrante |

## 6. Mapping officiel - Stock On Hand

Source CSV actuelle : `Stock On Hand.csv`.

Les colonnes utilisees pour calculer `on_hand_qty` et `on_hand_value` sont officiellement validees par l'encadrante. Les autres colonnes restent a confirmer lorsqu'aucune definition metier explicite n'a ete fournie.

Formule validee : `on_hand_qty`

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

Formule validee : `on_hand_value`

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

| Nom physique | Nom logique | Description metier | Source | Statut |
|---|---|---|---|---|
| DATAAREAID | data_area_id | Entite ou societe source probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| ITEMID | item_id | Reference article probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| INVENTDIMID | inventory_dimension_id | Identifiant de dimension inventaire probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| AVAILPHYSICAL | available_physical_quantity | Quantite physique disponible probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| PHYSICALVALUE | physical_value | Composant valide de `on_hand_value` | CSV Stock On Hand | Confirme |
| PHYSICALINVENT | physical_inventory_quantity | Inventaire physique probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| POSTEDVALUE | posted_value | Composant valide de `on_hand_value` | CSV Stock On Hand | Confirme |
| POSTEDQTY | posted_quantity | Composant valide de `on_hand_qty` | CSV Stock On Hand | Confirme |
| RECEIVED | received_quantity | Composant valide de `on_hand_qty` | CSV Stock On Hand | Confirme |
| DEDUCTED | deducted_quantity | Composant valide de `on_hand_qty` | CSV Stock On Hand | Confirme |
| REGISTERED | registered_quantity | Composant valide de `on_hand_qty` | CSV Stock On Hand | Confirme |
| PICKED | picked_quantity | Composant valide de `on_hand_qty` | CSV Stock On Hand | Confirme |
| RESERVPHYSICAL | reserved_physical_quantity | Reservation physique probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| ORDERED | ordered_quantity | Quantite commandee probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| ONORDER | on_order_quantity | Quantite en commande probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| RESERVORDERED | reserved_ordered_quantity | Reservation commandee probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| AVAILORDERED | available_ordered_quantity | Quantite commandee disponible probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| ARRIVED | arrived_quantity | Quantite arrivee probable | CSV Stock On Hand | A confirmer avec l'encadrante |
| ACCOUNTINGCURRENCY | accounting_currency | Devise comptable probable | CSV Stock On Hand | A confirmer avec l'encadrante |

## 7. Mapping officiel - Production

Source CSV actuelle : `Production Stagaires.csv`.

| Nom physique | Nom logique | Description metier | Source | Statut |
|---|---|---|---|---|
| AMOUNT | amount | Montant probable | CSV Production | A confirmer avec l'encadrante |
| Company | company | Societe probable | CSV Production | A confirmer avec l'encadrante |
| DATECALC | calculation_date | Date de calcul probable | CSV Production | A confirmer avec l'encadrante |
| DATEWIP | wip_date | Date WIP ; signification a confirmer | CSV Production | A confirmer avec l'encadrante |
| HOURPRICE | hour_price | Prix horaire probable | CSV Production | A confirmer avec l'encadrante |
| HOURS | hours | Nombre d'heures probable | CSV Production | A confirmer avec l'encadrante |
| INVENTDIMID | inventory_dimension_id | Identifiant de dimension inventaire probable | CSV Production | A confirmer avec l'encadrante |
| OPRID | operation_id | Identifiant operation probable | CSV Production | A confirmer avec l'encadrante |
| OPRNUM | operation_number | Numero operation probable | CSV Production | A confirmer avec l'encadrante |
| OPRPRIORITY | operation_priority | Priorite operation probable | CSV Production | A confirmer avec l'encadrante |
| PROCESSPERQTY | process_per_quantity | Processus ou temps par quantite ; signification a confirmer | CSV Production | A confirmer avec l'encadrante |
| PROCESSTIME | process_time | Temps de processus probable | CSV Production | A confirmer avec l'encadrante |
| ITEMID | item_id | Reference article probable | CSV Production | A confirmer avec l'encadrante |
| QTYERROR | error_quantity | Quantite en erreur probable | CSV Production | A confirmer avec l'encadrante |
| QTYPRICE | price_quantity | Quantite prix ; signification a confirmer | CSV Production | A confirmer avec l'encadrante |
| QTYGOOD | good_quantity | Quantite conforme probable | CSV Production | A confirmer avec l'encadrante |
| QTYSched | scheduled_quantity | Quantite planifiee probable | CSV Production | A confirmer avec l'encadrante |
| TOHOURS | to_hours | Conversion ou total d'heures ; signification a confirmer | CSV Production | A confirmer avec l'encadrante |
| BackOrderStatus | back_order_status | Statut backorder probable | CSV Production | A confirmer avec l'encadrante |
| ProdStatus | production_status | Statut de production probable | CSV Production | A confirmer avec l'encadrante |
| TransRefId | transaction_reference_id | Identifiant de reference transaction probable | CSV Production | A confirmer avec l'encadrante |
| ProductionStartDate | production_start_date | Date debut production probable | CSV Production | A confirmer avec l'encadrante |
| ProductionLastDate | production_last_date | Derniere date production probable | CSV Production | A confirmer avec l'encadrante |
| UnitProcessTime | unit_process_time | Temps de processus unitaire probable | CSV Production | A confirmer avec l'encadrante |
| SCHEDEND | scheduled_end | Fin planifiee ; signification a confirmer | CSV Production | A confirmer avec l'encadrante |
| REMAININVENTPHYSICAL | remaining_inventory_physical | Reste physique inventaire probable | CSV Production | A confirmer avec l'encadrante |

## 8. Colonnes logiques communes

Cette section recense les colonnes logiques observees dans plusieurs domaines. Elle ne valide aucune relation entre domaines. Elle indique seulement que le meme concept logique ou un concept proche apparait dans plusieurs sources.

| logical_name | used_in | confirmed | description |
|---|---|---|---|
| item_id | Achat, Vente, Stock Movements, Stock On Hand, Production | Non | Reference article probable ; relation inter-domaines a confirmer |
| currency_code | Achat, Vente, Stock Movements | Non | Devise probable |
| line_amount | Achat, Vente | Non | Montant de ligne probable |
| quantity_ordered | Achat, Vente | Non | Quantite commandee probable ou candidate |
| price_unit | Achat, Vente | Non | Unite ou base de prix candidate |
| shipping_date_requested | Achat, Vente | Non | Date de livraison ou expedition demandee probable |
| shipping_date_confirmed | Achat, Vente | Non | Date de livraison ou expedition confirmee probable |
| remaining_inventory_physical | Achat, Vente, Production | Non | Reste physique inventaire probable |
| data_area_id | Achat, Vente, Stock On Hand | Non | Entite ou societe source probable |
| company | Stock Movements, Production | Non | Societe probable |
| inventory_dimension_id | Stock Movements, Stock On Hand, Production | Non | Identifiant de dimension inventaire probable |
| posted_quantity | Stock On Hand | Oui | Composant valide de `on_hand_qty` |
| received_quantity | Stock On Hand | Oui | Composant valide de `on_hand_qty` |
| deducted_quantity | Stock On Hand | Oui | Composant valide de `on_hand_qty` |
| registered_quantity | Stock On Hand | Oui | Composant valide de `on_hand_qty` |
| picked_quantity | Stock On Hand | Oui | Composant valide de `on_hand_qty` |
| posted_value | Stock On Hand | Oui | Composant valide de `on_hand_value` |
| physical_value | Stock On Hand | Oui | Composant valide de `on_hand_value` |

## 9. Colonnes restant a confirmer

Les points suivants necessitent encore une validation metier. Ils proviennent uniquement des dictionnaires de donnees et du modele logique existant.

- Achat : confirmer si `ACCOUNTNUM` correspond bien a un compte fournisseur et s'il peut devenir une dimension fournisseur.
- Achat : clarifier la difference entre `PURCHQTY`, `QTYORDERED` et `QTYORDERED.1`.
- Achat : confirmer le role exact de `DATAAREAID`.
- Vente : clarifier la difference entre `SALESID` et `SALESID.1`.
- Vente : clarifier la difference entre `QTYORDERED` et `QTY`.
- Vente : confirmer le sens exact de `CONFIRMEDDLV`.
- Vente : confirmer le role exact de `CUSTACCOUNT`.
- Stock Movements : confirmer le rattachement exact du fichier `Stock Stagiaires.csv` au domaine Stock.
- Stock Movements : confirmer le sens de `REFERENCECATEGORY`, `STATUSISSUE`, `STATUSRECEIPT`, `REFERENCEID` et `INVENTTRANSID`.
- Stock On Hand : confirmer le sens des colonnes non utilisees dans les formules validees.
- Production : confirmer si `Production Stagaires.csv` appartient au chatbot Stock ou a un perimetre Production separe.
- Production : confirmer le sens de `DATEWIP`, `PROCESSPERQTY`, `QTYPRICE`, `TOHOURS` et `SCHEDEND`.
- Relations ERP : confirmer toutes les relations entre `ITEMID`, `PURCHID`, `ACCOUNTNUM`, `SALESID`, `CUSTACCOUNT`, `INVENTDIMID`, `REFERENCEID` et `TransRefId`.

## 10. Impact sur les developpements

Ce document permet de preparer les developpements suivants sans coupler le code aux exports CSV :

- Creation des Business Tools : chaque Tool devra declarer les colonnes logiques dont il a besoin.
- Generation des requetes SQL : les futures requetes SQL Server ERP devront retourner ou aliaser les colonnes vers les noms logiques attendus.
- Tool Calling : les schemas exposes au LLM devront utiliser les concepts logiques, pas les noms physiques des CSV.
- Prompts LLM : les prompts devront decrire les capacites metier via les noms logiques et les Tools disponibles, sans exposer les schemas physiques bruts.

Regle de reference :

- Les CSV et les futures tables SQL appartiennent a la couche physique.
- Les mappings appartiennent a la couche DATA.
- Les Business Tools consomment uniquement la couche logique.
- Le LLM ne doit jamais deduire lui-meme les mappings physiques.

Ce document est coherent avec `docs/08_logical_data_model.md` et doit etre maintenu a jour a chaque evolution validee des fichiers, des tables SQL ou des definitions metier.
