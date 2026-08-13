# Dictionnaire de donnees initial - Mouvements de stock

## Synthese

- Fichier source : `Stock Stagiaires.csv`
- Domaine suppose : mouvements de stock probables
- Statut de validation : candidat, a confirmer avec l'encadrante
- Nombre de lignes : 176383
- Nombre de colonnes : 16
- Qualite du header : valid
- Remarques qualite : BOM nettoye sur le nom de colonne `QTY`. Le rattachement exact de ce fichier au domaine Stock doit etre confirme. La colonne `INVOICEID` contient un volume important de valeurs manquantes.

## Colonnes

| Nom colonne | Type detecte | Valeurs manquantes | Role metier probable | Statut | Sensible | Utilisable pour KPI |
|---|---:|---:|---|---|---|---|
| QTY | int64 | 0 | Quantite de mouvement probable | probable | a confirmer | a confirmer |
| COSTAMOUNTPOSTED | int64 | 0 | Montant de cout comptabilise probable | probable | a confirmer | a confirmer |
| CURRENCYCODE | object | 0 | Devise probable | probable | a confirmer | a confirmer |
| DATEFINANCIAL | object | 0 | Date financiere probable | probable | a confirmer | a confirmer |
| COSTAMOUNTPHYSICAL | int64 | 0 | Montant de cout physique probable | probable | a confirmer | a confirmer |
| COSTAMOUNTADJUSTMENT | int64 | 0 | Ajustement de cout probable | probable | a confirmer | a confirmer |
| Company | object | 0 | Societe probable | probable | a confirmer | a confirmer |
| DatePhysical | object | 0 | Date physique probable | probable | a confirmer | a confirmer |
| REFERENCECATEGORY | int64 | 0 | Categorie de reference probable | a confirmer | a confirmer | a confirmer |
| INVENTDIMID | object | 0 | Identifiant de dimension inventaire probable | probable | a confirmer | a confirmer |
| ITEMID | object | 0 | Reference article probable | probable | a confirmer | a confirmer |
| STATUSISSUE | int64 | 0 | Statut de sortie probable | a confirmer | a confirmer | a confirmer |
| INVOICEID | object | 162565 | Identifiant facture probable | a confirmer | a confirmer | a confirmer |
| STATUSRECEIPT | int64 | 0 | Statut de reception probable | a confirmer | a confirmer | a confirmer |
| REFERENCEID | object | 0 | Identifiant de reference probable | probable | a confirmer | a confirmer |
| INVENTTRANSID | object | 0 | Identifiant de transaction inventaire probable | probable | a confirmer | a confirmer |
