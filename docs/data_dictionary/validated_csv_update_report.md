# Rapport de synthese - nouveaux CSV valides

## Perimetre

Cette analyse porte sur les nouveaux fichiers locaux :

- `purchase Stagaire.csv`
- `SALES Stagaire (1).csv`

Ces fichiers remplacent les anciennes versions incompletes pour les domaines Achat et Vente. L'analyse reste metadata-only : aucune ligne complete, aucune preview et aucune valeur de cellule ne sont documentees.

## Achat

### Colonnes confirmees dans le nouveau fichier

Le fichier Achat possede un header valide et 16 colonnes exploitables pour analyse initiale :

`ITEMID`, `PURCHQTY`, `PURCHPRICE`, `PURCHUNIT`, `LINEAMOUNT`, `CURRENCYCODE`, `DATAAREAID`, `QTYORDERED`, `PRICEUNIT`, `SHIPPINGDATEREQUESTED`, `SHIPPINGDATECONFIRMED`, `REMAININVENTPHYSICAL`, `QTYORDERED.1`, `Purch_status`, `PURCHID`, `ACCOUNTNUM`.

### Nouvelles colonnes

- `ACCOUNTNUM`

### Colonnes supprimees

- `Company`

### Changements de nom

- `PurchId` semble devenir `PURCHID`

### Changements de type

- `PURCHQTY` : `int64` vers `float64`
- `PURCHPRICE` : `int64` vers `float64`
- `LINEAMOUNT` : `int64` vers `float64`
- `QTYORDERED` : `int64` vers `float64`
- `QTYORDERED.1` : `int64` vers `float64`

### Questions restantes

- Confirmer si `ACCOUNTNUM` correspond au fournisseur ou a un autre type de compte.
- Clarifier la difference entre `PURCHQTY`, `QTYORDERED` et `QTYORDERED.1`.
- Confirmer si `DATAAREAID` remplace `Company` pour l'identification de l'entite.
- Definir si les 112 lignes dupliquees sont des doublons techniques ou des lignes metier legitimes.
- Verifier l'utilite analytique des colonnes constantes `SHIPPINGDATEREQUESTED` et `SHIPPINGDATECONFIRMED`.

## Vente

### Colonnes confirmees dans le nouveau fichier

Le fichier Vente possede maintenant un header valide et 19 colonnes exploitables pour analyse initiale :

`ITEMID`, `SALESID`, `SALESID.1`, `QTYORDERED`, `SALESPRICE`, `CURRENCYCODE`, `LINEAMOUNT`, `CONFIRMEDDLV`, `SALESUNIT`, `PRICEUNIT`, `CUSTACCOUNT`, `REMAININVENTPHYSICAL`, `SHIPPINGDATEREQUESTED`, `SHIPPINGDATECONFIRMED`, `RECEIPTDATEREQUESTED`, `RECEIPTDATECONFIRMED`, `QTY`, `sales_status`, `dataAreaId`.

### Nouvelles colonnes

Toutes les colonnes ci-dessus remplacent les anciens noms temporaires `column_1` a `column_18`.

### Colonnes supprimees

- `column_1` a `column_18`

### Changements de nom

Les changements de nom ne sont pas determinables proprement, car l'ancien fichier Vente n'avait pas de header metier valide.

### Changements de type

Les changements de type ne sont pas interpretables colonne par colonne, car les anciennes colonnes etaient temporaires et issues d'un header suspect.

### Questions restantes

- Confirmer la difference entre `SALESID` et `SALESID.1`.
- Confirmer le sens de `CONFIRMEDDLV`.
- Clarifier la difference entre `QTYORDERED` et `QTY`.
- Confirmer le role exact de `CUSTACCOUNT`.
- Definir si les 711 lignes dupliquees sont des doublons techniques ou des lignes metier legitimes.
- Verifier l'utilite analytique des colonnes constantes de dates et livraison.

## Stock On Hand

L'encadrante a confirme deux formules metier :

```text
On-Hand Qty =
POSTEDQTY
+ RECEIVED
- DEDUCTED
+ REGISTERED
- PICKED
```

```text
On-Hand Value =
POSTEDVALUE
+ PHYSICALVALUE
```

Ces formules peuvent servir de base aux futurs KPI Stock, apres validation des filtres, niveaux d'agregation et regles d'interpretation.

## Impacts sur les futurs KPI

- Achat : les futurs KPI peuvent s'appuyer prudemment sur des colonnes candidates comme `PURCHID`, `ITEMID`, `PURCHQTY`, `PURCHPRICE`, `LINEAMOUNT`, `CURRENCYCODE` et `ACCOUNTNUM`, mais les regles metier doivent etre validees avant implementation.
- Vente : les KPI Vente deviennent techniquement envisageables grace au nouveau header valide, notamment autour des quantites, prix, montants, clients, devises et statuts, mais aucun calcul definitif ne doit etre code avant validation.
- Stock : les KPI On-Hand Qty et On-Hand Value disposent maintenant de formules validees, mais les dimensions d'analyse comme article, societe, devise ou dimension inventaire doivent encore etre confirmees.
- Qualite data : les doublons et colonnes constantes doivent etre qualifies avec l'encadrante avant toute interpretation.
