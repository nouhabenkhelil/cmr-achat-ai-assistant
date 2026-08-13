# Analyse des donnees Achats

## Objectif

Documenter la structure, la qualite et les limites du futur fichier Excel Achats avant toute integration fonctionnelle dans l'assistant.

## Source de donnees

- Type de source attendu : fichier Excel.
- Emplacement local prevu : `data/raw/`.
- Statut actuel : fichier non disponible.
- Regle de securite : ne pas versionner le fichier Excel ni publier d'extraits de lignes.

## Structure attendue

A completer apres reception du fichier :

- Nom du fichier.
- Nombre de feuilles.
- Feuille principale a analyser.
- Volume de lignes.
- Volume de colonnes.
- Frequence de mise a jour.
- Proprietaire ou referent metier.

## Colonnes

Aucune colonne Achats n'est inventee a ce stade.

Pour chaque colonne observee, documenter :

- Nom exact.
- Definition metier.
- Obligatoire ou optionnelle.
- Exemple de format attendu, sans valeur sensible.
- Regle de gestion connue.

## Types

Pour chaque colonne observee, documenter :

- Type detecte par pandas.
- Type metier attendu.
- Ecarts entre type detecte et type attendu.
- Conversions necessaires.

## Valeurs manquantes

Pour chaque colonne observee, documenter :

- Nombre de valeurs manquantes.
- Pourcentage de valeurs manquantes.
- Impact metier.
- Regle de traitement proposee.

## Doublons

Documenter :

- Nombre de lignes dupliquees.
- Colonnes permettant d'identifier un doublon metier, a confirmer.
- Risque associe aux doublons.
- Regle de suppression ou conservation, a valider avec l'encadrant.

## Donnees sensibles

Verifier si le fichier contient :

- Donnees personnelles.
- Informations fournisseurs confidentielles.
- Prix, montants, conditions commerciales ou contrats.
- Identifiants internes.
- Commentaires libres pouvant contenir des informations sensibles.

Regle projet : l'API ne doit pas exposer les lignes du fichier, seulement des metadonnees et profils agreges.

## Mapping des colonnes Achats

Le mapping des colonnes est necessaire pour separer les concepts metier du format exact du fichier Excel. Le fichier peut utiliser des noms de colonnes internes, des abreviations, des libelles en plusieurs langues ou des conventions propres au CNT Group. L'application doit donc raisonner sur des colonnes logiques, puis relier ces concepts aux colonnes reelles apres reception du fichier.

Il ne faut pas coder directement avec les noms des colonnes Excel tant que le fichier n'a pas ete analyse et valide. Un nom de colonne peut changer, etre ambigu ou ne pas porter le meme sens metier que son libelle apparent. Coder directement sur ces noms rendrait le backend fragile et pourrait produire des interpretations incorrectes.

Apres reception du fichier, la validation se fera avec l'encadrant :

- Lister les colonnes reelles detectees dans le fichier.
- Associer chaque colonne utile a un concept logique candidat.
- Identifier les colonnes non utilisees ou sensibles.
- Confirmer les definitions metier et les regles de calcul.
- Documenter les mappings valides dans la documentation projet.
- Adapter les fonctionnalites MVP selon les colonnes reellement disponibles.

## Normalisation des donnees apres mapping

Le fichier Excel brut reste la source initiale fournie par le metier. Il doit etre conserve tel quel dans `data/raw/` pour garder une reference stable et eviter toute modification involontaire des donnees d'origine.

Le mapping relie les colonnes reelles du fichier Excel aux colonnes logiques utilisees par le backend. Par exemple, une colonne reelle validee avec l'encadrant pourra etre associee au concept logique `supplier_name`, sans que le code metier depende du libelle exact du fichier.

Les colonnes logiques constituent le format interne normalise. Les fonctions metier Achats travaillent uniquement avec ce format, ce qui rend le code plus robuste si les noms des colonnes Excel changent ou si un nouveau fichier utilise une convention differente.

Les donnees brutes ne sont jamais modifiees. La normalisation cree une vue de travail en memoire, selectionne uniquement les colonnes mappees, puis renomme ces colonnes vers les concepts logiques. Cette approche preserve le fichier source et limite les risques de confusion.

Les lignes du fichier ne sont pas exposees par l'API, car elles peuvent contenir des informations sensibles. Les endpoints de normalisation retournent seulement des metadonnees : volume, colonnes normalisees, types, valeurs manquantes, doublons et disponibilite des fonctionnalites.

Cette etape prepare les fonctions metier et le futur Tool Calling. Une fois le mapping valide, les tools pourront recevoir un DataFrame normalise avec des colonnes stables, puis executer des calculs controles sans demander au LLM d'interpreter directement le fichier brut.

## Analyse des fichiers CSV reçus

L'equipe prevoit maintenant un backend commun pour les domaines Achat, Vente et Stock. Les fichiers CSV attendus plus tard dans `data/raw/` sont :

- `Achat Stagiaires.csv`
- `sales stagiaire.csv`
- `Stock Stagiaires.csv`
- `Production Stagaires.csv`
- `Stock On Hand.csv`

Les fichiers reels envoyes via Google Drive ne sont pas encore accessibles localement. Le backend ne doit donc pas bloquer le developpement : l'endpoint de profilage CSV retourne un statut `missing` propre tant que les fichiers ne sont pas places dans `data/raw/`.

Le backend est pret a profiler ces CSV des qu'ils seront disponibles localement. Le profil retourne uniquement des metadonnees securisees : nom du fichier, chemin configure, disponibilite, volumes, colonnes, types detectes, valeurs manquantes, doublons, colonnes vides et colonnes constantes. Il ne retourne jamais de lignes completes, d'exemples de valeurs ou de preview de donnees.

Le profilage CSV nettoie les noms de colonnes avant exposition. Un BOM invisible detecte en debut de nom, comme dans `PurchId`, `QTY`, `AMOUNT` ou `DATAAREAID`, est supprime afin de faciliter le mapping ulterieur sans changer la casse ni inventer de libelles metier.

Le fichier Vente (`sales stagiaire.csv`, ou `sales stagaire.csv` si le nom exact du fichier local differe) semble probablement ne pas contenir de headers valides : certaines valeurs de donnees peuvent etre lues par pandas comme noms de colonnes. Le backend signale ce cas avec un diagnostic de header suspect et peut masquer ces noms lorsqu'ils ressemblent a des valeurs de ligne.

Les fichiers `Production Stagaires.csv` et `Stock On Hand.csv` doivent etre clarifies avec l'encadrante afin de confirmer leur role dans les domaines Achat, Vente et Stock. Les KPI ne seront definis qu'apres analyse reelle des colonnes disponibles et validation metier.

## Dictionnaire de donnees initial et mappings candidats

Les dictionnaires de donnees initiaux sont disponibles dans `docs/data_dictionary/`. Ils documentent les cinq fichiers CSV a partir du profilage metadata-only :

- `docs/data_dictionary/achat_data_dictionary.md`
- `docs/data_dictionary/vente_data_dictionary.md`
- `docs/data_dictionary/stock_movements_data_dictionary.md`
- `docs/data_dictionary/production_data_dictionary.md`
- `docs/data_dictionary/stock_on_hand_data_dictionary.md`

Ces documents ne contiennent aucune ligne reelle, aucune preview et aucune valeur de cellule. Ils listent uniquement des metadonnees techniques : volumes, noms de colonnes nettoyes, types detectes, valeurs manquantes et diagnostic de qualite des headers.

Des mappings candidats sont ajoutes dans `config/mappings/` :

- `config/mappings/achat_mapping.candidate.json`
- `config/mappings/vente_mapping.candidate.json`
- `config/mappings/stock_mapping.candidate.json`

Ces mappings restent provisoires. Les roles metier, les colonnes sensibles et l'utilisation eventuelle pour des KPI doivent etre confirmes avec l'encadrante avant toute activation fonctionnelle.

## Mise a jour avec les CSV Achat et Vente valides

De nouveaux fichiers valides ont ete fournis pour Achat et Vente :

- `purchase Stagaire.csv`
- `SALES Stagaire (1).csv`

Les dictionnaires Achat et Vente ont ete mis a jour a partir de ces fichiers. Le fichier Vente dispose maintenant d'un header metier valide, ce qui remplace l'ancien diagnostic base sur `column_1` a `column_18`.

Le rapport de comparaison est disponible dans `docs/data_dictionary/validated_csv_update_report.md`. Il recense les colonnes confirmees dans les nouveaux fichiers, les colonnes ajoutees ou supprimees, les changements de nom probables, les changements de type et les questions restantes pour l'encadrante.

Pour Stock On Hand, deux formules metier ont ete confirmees :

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

Aucun endpoint, service, tool ou test n'est modifie par cette mise a jour. Elle concerne uniquement la connaissance metier et la documentation.

## Questions a poser a l'encadrant

- Quelle feuille Excel fait reference pour l'analyse ?
- Quelles colonnes sont obligatoires ?
- Quelles colonnes sont sensibles ou confidentielles ?
- Quelles colonnes peuvent servir de cles d'identification ?
- Comment traiter les valeurs manquantes ?
- Comment definir un doublon metier ?
- Quelle est la frequence de mise a jour du fichier ?
- Qui valide les interpretations metier ?

## Checklist de validation

- [ ] Fichier recu et place dans `data/raw/`.
- [ ] Extension validee : `.xlsx` ou `.xls`.
- [ ] Feuilles listees.
- [ ] Feuille principale confirmee.
- [ ] Colonnes documentees.
- [ ] Types analyses.
- [ ] Valeurs manquantes mesurees.
- [ ] Doublons mesures.
- [ ] Donnees sensibles identifiees.
- [ ] Regles de confidentialite validees.
- [ ] Questions metier bloqueantes clarifiees.
