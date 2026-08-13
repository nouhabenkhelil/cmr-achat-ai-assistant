# Chatbot Assistant IA Achats

Socle technique initial du projet de stage "Chatbot Assistant IA Achats" pour consulter et analyser des donnees Achats du CNT Group.

Ce depot contient uniquement la base FastAPI. Aucun LLM, modele Qwen, integration Teams, fichier Excel ou donnees Achats fictives ne sont integres a ce stade.

## Structure

```text
app/
  api/routes/
  core/
  schemas/
  services/
  tools/
  repositories/
  data_access/
  prompts/
data/
  raw/
  processed/
docs/
tests/
```

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

## Lancer l'API

```bash
uvicorn app.main:app --reload
```

L'API expose :

- `GET /api/health`
- `POST /api/chat`

## Tests

```bash
pytest
```

Sur Windows, la commande recommandee est :

```powershell
.\scripts\run_tests.ps1
```

Ce script utilise un dossier temporaire unique sous `.tmp/` a chaque execution et desactive le cache pytest, afin d'eviter les verrous intermittents sur les dossiers temporaires.

Certains tests generent automatiquement de petits fichiers Excel temporaires dans les dossiers `tmp_path` de pytest. Ces fichiers contiennent uniquement des donnees synthetiques de test et ne representent pas les donnees du CNT Group.

Aucun fichier Excel reel ne doit etre ajoute au repository. Les fichiers Achats reels doivent rester locaux et exclus de Git.

Les fichiers CSV reels Achat, Vente et Stock doivent rester dans `data/raw/` et ne doivent jamais etre pousses sur Git. Les tests CSV utilisent uniquement des fichiers synthetiques temporaires generes dans `tmp_path`.

## Integration du fichier Excel Achats

La procedure d'integration du vrai fichier Excel Achats est documentee dans [docs/07_excel_integration_guide.md](docs/07_excel_integration_guide.md).

Le fichier Excel reel doit rester local dans `data/raw/` et ne doit jamais etre pousse sur GitHub.

## Donnees

Les dossiers `data/raw` et `data/processed` sont conserves avec des fichiers `.gitkeep`.
Leur contenu est ignore par Git afin d'eviter de versionner des fichiers Excel ou des donnees sensibles.
