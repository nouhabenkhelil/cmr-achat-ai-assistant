# Dictionnaire de donnees - Vente

## Synthese

- Fichier source : `SALES Stagaire (1).csv` (nom local observe ; a rapprocher du fichier annonce `sales stagaires.csv`)
- Domaine : Vente
- Statut de validation : fichier remplace valide pour analyse initiale ; definitions metier a confirmer colonne par colonne
- Nombre de lignes : 4489
- Nombre de colonnes : 19
- Qualite du header : valid
- Avertissements header : aucun
- Lignes dupliquees : 711
- Colonnes vides : aucune
- Colonnes constantes : `CONFIRMEDDLV`, `SHIPPINGDATEREQUESTED`, `SHIPPINGDATECONFIRMED`, `RECEIPTDATEREQUESTED`, `RECEIPTDATECONFIRMED`
- Remarques qualite : le nouveau fichier remplace l'ancien fichier Vente sans header metier valide. Les noms temporaires `column_1` a `column_18` ne doivent plus servir de base documentaire. La presence de `SALESID` et `SALESID.1` doit etre clarifiee avant tout mapping definitif.

## Comparaison avec l'ancien dictionnaire

- Ancien header : suspect, colonnes temporaires `column_1` a `column_18`
- Nouveau header : valid, 19 colonnes metier lisibles
- Nouvelles colonnes documentees : `ITEMID`, `SALESID`, `SALESID.1`, `QTYORDERED`, `SALESPRICE`, `CURRENCYCODE`, `LINEAMOUNT`, `CONFIRMEDDLV`, `SALESUNIT`, `PRICEUNIT`, `CUSTACCOUNT`, `REMAININVENTPHYSICAL`, `SHIPPINGDATEREQUESTED`, `SHIPPINGDATECONFIRMED`, `RECEIPTDATEREQUESTED`, `RECEIPTDATECONFIRMED`, `QTY`, `sales_status`, `dataAreaId`
- Colonnes supprimees : `column_1` a `column_18`
- Changements de nom : non determinables, car l'ancien fichier ne contenait pas de header metier valide
- Volume : passage de 609957 lignes a 4489 lignes

## Colonnes

| Nom colonne | Type detecte | Valeurs manquantes | Role metier probable | Statut | Sensible | Utilisable pour KPI |
|---|---:|---:|---|---|---|---|
| ITEMID | object | 0 | Reference article probable | probable | a confirmer | a confirmer |
| SALESID | object | 0 | Identifiant probable de commande ou document de vente | probable | a confirmer | a confirmer |
| SALESID.1 | object | 0 | Deuxieme colonne liee a `SALESID`, origine a clarifier | a confirmer | a confirmer | a confirmer |
| QTYORDERED | float64 | 0 | Quantite commandee probable | probable | a confirmer | a confirmer |
| SALESPRICE | float64 | 0 | Prix de vente probable | probable | a confirmer | a confirmer |
| CURRENCYCODE | object | 0 | Devise probable | probable | a confirmer | a confirmer |
| LINEAMOUNT | float64 | 0 | Montant de ligne probable | probable | a confirmer | a confirmer |
| CONFIRMEDDLV | object | 0 | Information de livraison confirmee probable | a confirmer | a confirmer | a confirmer |
| SALESUNIT | object | 0 | Unite de vente probable | probable | a confirmer | a confirmer |
| PRICEUNIT | float64 | 0 | Unite ou base de prix candidate | a confirmer | a confirmer | a confirmer |
| CUSTACCOUNT | object | 0 | Compte client probable | probable | a confirmer | a confirmer |
| REMAININVENTPHYSICAL | int64 | 0 | Reste physique inventaire probable | a confirmer | a confirmer | a confirmer |
| SHIPPINGDATEREQUESTED | object | 0 | Date d'expedition demandee probable | probable | a confirmer | a confirmer |
| SHIPPINGDATECONFIRMED | object | 0 | Date d'expedition confirmee probable | probable | a confirmer | a confirmer |
| RECEIPTDATEREQUESTED | object | 0 | Date de reception demandee probable | a confirmer | a confirmer | a confirmer |
| RECEIPTDATECONFIRMED | object | 0 | Date de reception confirmee probable | a confirmer | a confirmer | a confirmer |
| QTY | int64 | 0 | Quantite probable | a confirmer | a confirmer | a confirmer |
| sales_status | object | 0 | Statut vente probable | probable | a confirmer | a confirmer |
| dataAreaId | object | 0 | Entite ou societe source probable | a confirmer | a confirmer | a confirmer |
