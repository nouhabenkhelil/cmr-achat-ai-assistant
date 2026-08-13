# Dictionnaire de donnees initial

Ces dictionnaires documentent les cinq fichiers CSV actuellement profiles par le backend.

Ils sont bases uniquement sur le profilage metadata-only expose par `GET /api/data/files/profile` :

- noms de fichiers ;
- noms de colonnes nettoyes ;
- types detectes par pandas ;
- compteurs de lignes et colonnes ;
- valeurs manquantes par colonne ;
- diagnostic de qualite des headers.

Aucune ligne reelle, aucune preview et aucune valeur de cellule ne sont exposees dans ces documents.

Les roles metier indiques sont des hypotheses prudentes a confirmer avec l'encadrante. Les KPI definitifs seront decides uniquement apres validation metier des fichiers, des colonnes et des regles de calcul.
