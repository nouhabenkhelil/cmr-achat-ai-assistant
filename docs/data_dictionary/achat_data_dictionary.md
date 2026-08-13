# Dictionnaire de donnees - Achat

## Synthese

- Fichier source : `purchase Stagaire.csv` (nom local observe ; a rapprocher du fichier annonce `purchase stagaires.csv`)
- Domaine : Achat
- Statut de validation : fichier remplace valide pour analyse initiale ; definitions metier a confirmer colonne par colonne
- Nombre de lignes : 10354
- Nombre de colonnes : 16
- Qualite du header : valid
- Avertissements header : aucun
- Lignes dupliquees : 112
- Colonnes vides : aucune
- Colonnes constantes : `SHIPPINGDATEREQUESTED`, `SHIPPINGDATECONFIRMED`
- Remarques qualite : les headers sont exploitables. Le nouveau fichier ajoute `ACCOUNTNUM`, qui semble porter une information de compte fournisseur, mais son role exact doit etre confirme par l'encadrante. La presence de `QTYORDERED` et `QTYORDERED.1` doit etre expliquee avant tout mapping definitif.

## Comparaison avec l'ancien dictionnaire

- Nouvelle colonne : `ACCOUNTNUM`
- Colonne supprimee : `Company`
- Changement de nom probable : `PurchId` devient `PURCHID`
- Changements de type detectes : `PURCHQTY`, `PURCHPRICE`, `LINEAMOUNT`, `QTYORDERED` et `QTYORDERED.1` passent de `int64` a `float64`
- Volume : passage de 105787 lignes a 10354 lignes

## Colonnes

| Nom colonne | Type detecte | Valeurs manquantes | Role metier probable | Statut | Sensible | Utilisable pour KPI |
|---|---:|---:|---|---|---|---|
| ITEMID | object | 0 | Reference article probable | probable | a confirmer | a confirmer |
| PURCHQTY | float64 | 0 | Quantite d'achat probable | probable | a confirmer | a confirmer |
| PURCHPRICE | float64 | 0 | Prix d'achat probable | probable | a confirmer | a confirmer |
| PURCHUNIT | object | 2 | Unite d'achat probable | probable | a confirmer | a confirmer |
| LINEAMOUNT | float64 | 0 | Montant de ligne probable | probable | a confirmer | a confirmer |
| CURRENCYCODE | object | 0 | Devise probable | probable | a confirmer | a confirmer |
| DATAAREAID | object | 0 | Entite ou societe source probable | a confirmer | a confirmer | a confirmer |
| QTYORDERED | float64 | 0 | Quantite commandee candidate | a confirmer | a confirmer | a confirmer |
| PRICEUNIT | float64 | 0 | Unite ou base de prix candidate | a confirmer | a confirmer | a confirmer |
| SHIPPINGDATEREQUESTED | object | 0 | Date de livraison demandee probable | probable | a confirmer | a confirmer |
| SHIPPINGDATECONFIRMED | object | 0 | Date de livraison confirmee probable | probable | a confirmer | a confirmer |
| REMAININVENTPHYSICAL | float64 | 0 | Reste physique inventaire probable | a confirmer | a confirmer | a confirmer |
| QTYORDERED.1 | float64 | 0 | Deuxieme colonne de quantite commandee, origine a clarifier | a confirmer | a confirmer | a confirmer |
| Purch_status | object | 0 | Statut achat probable | probable | a confirmer | a confirmer |
| PURCHID | object | 0 | Identifiant probable de commande d'achat | probable | a confirmer | a confirmer |
| ACCOUNTNUM | object | 0 | Compte fournisseur probable, a valider | a confirmer | a confirmer | a confirmer |
