# Guide d'integration du fichier Excel Achats

## Objectif du guide

Ce guide decrit la procedure a suivre lorsque le vrai fichier Excel Achats sera recu. Il vise a integrer le fichier de maniere controlee, sans exposer de donnees confidentielles et sans coder directement avec les noms de colonnes Excel.

## Ou placer le fichier Excel

Placer le fichier recu dans le dossier `data/raw/`.

Ce dossier est prevu pour les fichiers sources bruts. Il est ignore par Git afin d'eviter de versionner des donnees sensibles.

## Pourquoi ne jamais modifier le fichier brut

Le fichier brut doit rester une reference stable. Toute transformation doit etre faite en memoire par le backend ou dans `data/processed/` si une etape future le justifie.

Modifier le fichier source pourrait rendre l'analyse difficile a verifier, introduire des erreurs et compliquer les echanges avec l'encadrant.

## Pourquoi ne jamais pousser le fichier sur GitHub

Le fichier peut contenir des donnees confidentielles : fournisseurs, montants, commandes, prix, identifiants internes ou commentaires libres. Ces fichiers ne doivent jamais etre pousses sur GitHub.

Avant tout commit, lancer le script :

```bash
python scripts/check_git_data_safety.py
```

## Configurer EXCEL_FILE_PATH dans .env

Creer un fichier `.env` local a partir de `.env.example`, puis renseigner le chemin du fichier :

```env
EXCEL_FILE_PATH="data/raw/<nom_du_fichier_excel>.xlsx"
```

Le fichier `.env` est local et ne doit pas etre versionne.

## Lancer le backend

Depuis la racine du projet :

```bash
.venv\Scripts\activate
uvicorn app.main:app --reload
```

## Tester le profilage du fichier

Appeler :

```text
GET /api/purchases/data-profile
```

Ce endpoint doit retourner uniquement des metadonnees : feuilles, colonnes, types detectes, valeurs manquantes et doublons. Il ne doit pas retourner les lignes du fichier.

## Interpreter les colonnes retournees

Les colonnes retournees sont les noms reels presents dans le fichier Excel. Elles ne doivent pas etre utilisees directement dans les fonctions metier.

Elles servent a construire un mapping entre colonnes reelles et colonnes logiques.

## Construire le mapping reel

Utiliser le fichier d'exemple :

```text
config/purchase_column_mapping.example.json
```

Ce fichier montre uniquement la structure attendue. Il utilise des placeholders et ne doit pas contenir de donnees confidentielles.

Le mapping reel devra etre construit apres analyse du fichier et validation avec l'encadrant. La cle est la colonne logique, la valeur est le nom reel de la colonne Excel :

```json
{
  "supplier_name": "<nom_colonne_fournisseur_dans_excel>",
  "total_amount": "<nom_colonne_montant_total_dans_excel>"
}
```

## Tester la validation du mapping

Appeler :

```text
POST /api/purchases/data/normalization/validate
```

Exemple de payload avec placeholders :

```json
{
  "raw_columns": ["<colonne_reelle_1>", "<colonne_reelle_2>"],
  "mapping": {
    "supplier_name": "<colonne_reelle_1>",
    "total_amount": "<colonne_reelle_2>"
  }
}
```

La reponse indique si le mapping est valide, quelles colonnes sont reconnues, quelles colonnes reelles manquent et quelles colonnes logiques sont inconnues.

## Tester le profil normalise

Appeler :

```text
POST /api/purchases/data/normalization/profile
```

Exemple de payload avec placeholders :

```json
{
  "mapping": {
    "supplier_name": "<colonne_reelle_fournisseur>",
    "total_amount": "<colonne_reelle_montant>"
  },
  "sheet_name": null
}
```

La reponse doit contenir uniquement un profil agrege : nombre de lignes, nombre de colonnes, colonnes normalisees, types, valeurs manquantes, doublons et fonctionnalites possibles ou impossibles.

## Identifier les fonctionnalites possibles et impossibles

Le profil normalise liste :

- `possible_features` : fonctionnalites techniquement possibles avec les colonnes logiques disponibles.
- `unavailable_features` : fonctionnalites impossibles tant que certaines colonnes logiques manquent.

Ces resultats doivent etre valides avec l'encadrant avant toute activation metier.

## Que faire en cas de colonnes manquantes

Si une colonne reelle manque :

- verifier l'orthographe exacte dans le profil Excel ;
- verifier la feuille selectionnee ;
- demander a l'encadrant si une autre colonne porte le meme sens metier ;
- retirer la fonctionnalite concernee du MVP si la colonne n'existe pas.

## Que faire si le fichier contient plusieurs feuilles

Lister les feuilles avec `GET /api/purchases/data-profile`, puis demander a l'encadrant quelle feuille fait reference.

Le champ `sheet_name` de `/api/purchases/data/normalization/profile` permet de tester une feuille precise.

## Que faire si les montants sont en format texte

Documenter le format observe : separateur decimal, espaces, devise dans la cellule, symboles ou valeurs non numeriques.

Ne pas corriger manuellement le fichier brut. La conversion devra etre ajoutee dans une etape de transformation controlee.

## Que faire si les dates ne sont pas reconnues

Documenter le format observe et verifier si Excel stocke la colonne comme date ou comme texte.

Ne pas modifier le fichier brut. La conversion devra etre ajoutee dans une couche de normalisation ou de nettoyage validee.

## Checklist finale d'integration

- [ ] Fichier recu et place dans `data/raw/`.
- [ ] Fichier absent de Git et de GitHub.
- [ ] `EXCEL_FILE_PATH` configure dans `.env`.
- [ ] Backend lance localement.
- [ ] Profil Excel consulte avec `/api/purchases/data-profile`.
- [ ] Feuille principale identifiee.
- [ ] Colonnes reelles listees.
- [ ] Mapping reel construit sans donnees confidentielles.
- [ ] Mapping valide avec `/api/purchases/data/normalization/validate`.
- [ ] Profil normalise teste avec `/api/purchases/data/normalization/profile`.
- [ ] Fonctionnalites possibles et impossibles identifiees.
- [ ] Questions metier restantes notees pour l'encadrant.
- [ ] Script `scripts/check_git_data_safety.py` lance avant commit.
