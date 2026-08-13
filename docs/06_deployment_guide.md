# Guide de deploiement

Le deploiement sera precise apres stabilisation de l'architecture et des dependances.

Pour le developpement local, utiliser Uvicorn avec l'application FastAPI.

## Logs et variables d'environnement

Le backend configure les logs au demarrage de l'application. Les messages sont envoyes a la console et dans un fichier local.

Variables disponibles:

```env
LOG_LEVEL=INFO
LOG_FILE_PATH=logs/app.log
```

Par defaut, le fichier de logs est cree dans `logs/app.log`. Le dossier `logs/` est cree automatiquement si necessaire.

Regle de securite: les logs ne doivent jamais stocker de donnees sensibles, de lignes Excel, de valeurs de cellules, de mapping complet ou de resultats Achats detailles. Ils doivent rester limites aux metadonnees utiles au diagnostic: methode HTTP, chemin, statut, duree, intention detectee, tool selectionne et type d'erreur.
