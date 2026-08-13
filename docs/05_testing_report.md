# Rapport de tests

Tests initiaux prevus :

- Verification de `GET /api/health`.
- Verification de `POST /api/chat`.
- Validation Pydantic d'une question vide.

## Tests de bout en bout avec donnees synthetiques

Des tests de bout en bout utilisent un fichier Excel temporaire genere par `pytest` dans `tmp_path`. Ces donnees sont strictement synthetiques et ne representent pas CNT Group. Elles servent uniquement a valider le pipeline technique tant que le vrai fichier Excel Achats n'est pas disponible.

Les flux testes couvrent le profilage Excel, la validation du mapping, la normalisation, le Tool Router, l'endpoint `POST /api/purchases/tools/execute` et le chat simple sans LLM via `POST /api/chat`.

Ces tests verifient aussi que les endpoints de profilage ne retournent pas de lignes de donnees et que les fichiers Excel temporaires ne sont pas crees dans `data/raw`.

Limite actuelle: les calculs valident seulement le comportement technique sur des donnees de test. Les KPI metier reels, les noms de colonnes definitifs et les interpretations Achats devront etre valides uniquement apres reception et analyse du vrai fichier Excel.
