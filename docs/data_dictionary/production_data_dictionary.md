# Dictionnaire de donnees initial - Production

## Synthese

- Fichier source : `Production Stagaires.csv`
- Domaine suppose : donnees de production probables
- Statut de validation : candidat, a confirmer avec l'encadrante
- Nombre de lignes : 104509
- Nombre de colonnes : 26
- Qualite du header : valid
- Remarques qualite : Le rattachement de ce fichier au chatbot Stock ou a un perimetre Production separe doit etre confirme. Plusieurs colonnes ont 13 valeurs manquantes et devront etre examinees apres validation metier.

## Colonnes

| Nom colonne | Type detecte | Valeurs manquantes | Role metier probable | Statut | Sensible | Utilisable pour KPI |
|---|---:|---:|---|---|---|---|
| AMOUNT | float64 | 0 | Montant probable | probable | a confirmer | a confirmer |
| Company | object | 0 | Societe probable | probable | a confirmer | a confirmer |
| DATECALC | object | 0 | Date de calcul probable | probable | a confirmer | a confirmer |
| DATEWIP | object | 0 | Date WIP probable | a confirmer | a confirmer | a confirmer |
| HOURPRICE | float64 | 0 | Prix horaire probable | probable | a confirmer | a confirmer |
| HOURS | float64 | 0 | Nombre d'heures probable | probable | a confirmer | a confirmer |
| INVENTDIMID | object | 13 | Identifiant de dimension inventaire probable | probable | a confirmer | a confirmer |
| OPRID | object | 0 | Identifiant operation probable | probable | a confirmer | a confirmer |
| OPRNUM | int64 | 0 | Numero operation probable | probable | a confirmer | a confirmer |
| OPRPRIORITY | int64 | 0 | Priorite operation probable | probable | a confirmer | a confirmer |
| PROCESSPERQTY | float64 | 13 | Temps ou processus par quantite probable | a confirmer | a confirmer | a confirmer |
| PROCESSTIME | float64 | 0 | Temps de processus probable | probable | a confirmer | a confirmer |
| ITEMID | object | 0 | Reference article probable | probable | a confirmer | a confirmer |
| QTYERROR | float64 | 0 | Quantite en erreur probable | probable | a confirmer | a confirmer |
| QTYPRICE | float64 | 0 | Quantite prix probable | a confirmer | a confirmer | a confirmer |
| QTYGOOD | float64 | 0 | Quantite conforme probable | probable | a confirmer | a confirmer |
| QTYSched | float64 | 13 | Quantite planifiee probable | probable | a confirmer | a confirmer |
| TOHOURS | float64 | 13 | Conversion ou total d'heures probable | a confirmer | a confirmer | a confirmer |
| BackOrderStatus | object | 13 | Statut backorder probable | probable | a confirmer | a confirmer |
| ProdStatus | object | 13 | Statut de production probable | probable | a confirmer | a confirmer |
| TransRefId | object | 0 | Identifiant de reference transaction probable | probable | a confirmer | a confirmer |
| ProductionStartDate | object | 13 | Date debut production probable | probable | a confirmer | a confirmer |
| ProductionLastDate | object | 13 | Derniere date production probable | probable | a confirmer | a confirmer |
| UnitProcessTime | float64 | 13 | Temps de processus unitaire probable | probable | a confirmer | a confirmer |
| SCHEDEND | object | 13 | Date ou fin planifiee probable | a confirmer | a confirmer | a confirmer |
| REMAININVENTPHYSICAL | float64 | 13 | Reste physique inventaire probable | a confirmer | a confirmer | a confirmer |
