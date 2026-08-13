# Dictionnaire de donnees initial - Stock On Hand

## Synthese

- Fichier source : `Stock On Hand.csv`
- Domaine suppose : etat de stock disponible probable
- Statut de validation : structure candidate ; formules On-Hand Qty et On-Hand Value confirmees par l'encadrante
- Nombre de lignes : 58157
- Nombre de colonnes : 19
- Qualite du header : valid
- Remarques qualite : Le fichier decrit un etat de stock disponible probable. Les formules On-Hand Qty et On-Hand Value sont validees par l'encadrante, mais les autres interpretations de colonnes restent a confirmer avant tout KPI complementaire.

## Regles metier validees

### On-Hand Qty

```text
On-Hand Qty =
POSTEDQTY
+ RECEIVED
- DEDUCTED
+ REGISTERED
- PICKED
```

### On-Hand Value

```text
On-Hand Value =
POSTEDVALUE
+ PHYSICALVALUE
```

## Colonnes

| Nom colonne | Type detecte | Valeurs manquantes | Role metier probable | Statut | Sensible | Utilisable pour KPI |
|---|---:|---:|---|---|---|---|
| DATAAREAID | object | 0 | Entite ou societe source probable | probable | a confirmer | a confirmer |
| ITEMID | object | 0 | Reference article probable | probable | a confirmer | a confirmer |
| INVENTDIMID | object | 0 | Identifiant de dimension inventaire probable | probable | a confirmer | a confirmer |
| AVAILPHYSICAL | float64 | 0 | Quantite physique disponible probable | probable | a confirmer | a confirmer |
| PHYSICALVALUE | float64 | 0 | Composant valide de On-Hand Value | confirme | a confirmer | oui |
| PHYSICALINVENT | float64 | 0 | Inventaire physique probable | probable | a confirmer | a confirmer |
| POSTEDVALUE | float64 | 0 | Composant valide de On-Hand Value | confirme | a confirmer | oui |
| POSTEDQTY | float64 | 0 | Composant valide de On-Hand Qty | confirme | a confirmer | oui |
| RECEIVED | float64 | 0 | Composant valide de On-Hand Qty | confirme | a confirmer | oui |
| DEDUCTED | float64 | 0 | Composant valide de On-Hand Qty | confirme | a confirmer | oui |
| REGISTERED | float64 | 0 | Composant valide de On-Hand Qty | confirme | a confirmer | oui |
| PICKED | float64 | 0 | Composant valide de On-Hand Qty | confirme | a confirmer | oui |
| RESERVPHYSICAL | float64 | 0 | Reservation physique probable | probable | a confirmer | a confirmer |
| ORDERED | float64 | 0 | Quantite commandee probable | probable | a confirmer | a confirmer |
| ONORDER | float64 | 0 | Quantite en commande probable | probable | a confirmer | a confirmer |
| RESERVORDERED | float64 | 0 | Reservation commandee probable | probable | a confirmer | a confirmer |
| AVAILORDERED | float64 | 0 | Quantite commandee disponible probable | probable | a confirmer | a confirmer |
| ARRIVED | float64 | 0 | Quantite arrivee probable | probable | a confirmer | a confirmer |
| ACCOUNTINGCURRENCY | object | 0 | Devise comptable probable | probable | a confirmer | a confirmer |
