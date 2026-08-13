# Architecture

Socle initial base sur FastAPI avec separation entre routes API, schemas Pydantic, services, repositories, acces aux donnees, outils et prompts.

L'integration LLM, l'integration Excel et les connecteurs externes seront ajoutes dans des etapes ulterieures.

## Couche metier Achats et fonctions candidates

Les fonctions metier Achats sont separees du LLM afin de garder les calculs deterministes, testables et auditables. Le LLM pourra plus tard comprendre une demande utilisateur et choisir un outil, mais il ne doit pas etre responsable de calculer lui-meme les montants ou les classements.

Ces fonctions utilisent uniquement des colonnes logiques normalisees, comme `supplier_name`, `purchase_order_id` ou `total_amount`. Elles ne dependent pas des noms reels des colonnes Excel, car ces noms ne seront connus et valides qu'apres reception du fichier Achats.

Le LLM ne doit pas calculer directement les montants, car il pourrait produire des approximations, confondre des colonnes ou inventer des resultats. Les montants doivent etre calcules par du code Python controle, a partir de donnees structurees et de regles explicites.

Les tools Achats restent en statut `candidate` tant que le fichier Excel reel n'a pas ete analyse. Ce statut indique que les fonctions sont preparees techniquement, mais que leur activation metier dependra du mapping valide avec l'encadrant et de la presence effective des colonnes logiques necessaires.

## Tool Router et execution controlee des tools Achats

Le Tool Router est la couche backend qui execute un tool Achats par son nom, apres validation du nom du tool, des parametres et des colonnes logiques disponibles. Il sert d'intermediaire entre une future decision de Tool Calling et les fonctions metier deterministes de `purchase_analysis_service.py`.

Le LLM ne doit pas executer directement les fonctions Python. Son role futur sera de comprendre la question utilisateur et de proposer un tool adapte. L'execution reste cote backend afin de garder un controle strict sur les tools autorises, les parametres acceptes, les limites de taille de reponse et les erreurs retournees.

Cette separation evite qu'un modele appelle une fonction inexistante, passe des parametres dangereux ou produise des resultats non auditables. Le backend verifie aussi les colonnes obligatoires avant execution, car les fonctions Achats travaillent uniquement sur un DataFrame normalise issu du mapping valide.

Cette etape prepare le futur Tool Calling avec Qwen: la sequence cible sera question utilisateur, choix du tool par le LLM, execution controlee par le backend, puis retour structure. Elle est realisee avant l'integration du LLM pour tester l'execution des tools de facon deterministe, sans ambiguite introduite par le modele.

Les erreurs doivent rester controlees pour ne pas faire planter l'application et pour fournir des causes exploitables: fichier Excel absent, mapping requis, tool inconnu, parametre invalide ou colonne logique manquante. Aucune integration Qwen, Hugging Face Transformers, Teams ou connexion de `/api/chat` aux tools n'est faite a ce stade.

## Chat simple sans LLM

Une version temporaire de `/api/chat` est ajoutee sans LLM afin de tester le pipeline conversationnel avant l'integration de Qwen. Cette couche recoit la question utilisateur, applique des regles deterministes simples, selectionne un tool Achats candidat quand l'intention est claire, puis demande un mapping ou execute le Tool Router si les donnees necessaires sont disponibles.

Les regles simples remplacent provisoirement Qwen uniquement pour la detection d'intention. Elles reconnaissent quelques formulations francaises et anglaises pour le montant total des achats, le classement fournisseurs par montant, le classement fournisseurs par nombre de commandes et la synthese des achats.

Cette approche permet de valider les contrats API, les erreurs controlees, le chargement normalise et l'execution des tools sans introduire les incertitudes d'un modele. Elle ne produit pas de reponse metier inventee: si l'intention est inconnue, si le mapping manque ou si le fichier Excel est absent, le backend le dit explicitement.

La limite principale est la couverture linguistique reduite. Les mots-cles ne remplacent pas une vraie comprehension de la demande utilisateur. Plus tard, Qwen remplacera cette detection d'intention temporaire, tandis que le backend conservera le meme role d'execution controlee, de validation des parametres et de protection contre les erreurs.

## Logging, audit et observabilite

Les logs sont essentiels pour un chatbot d'entreprise, car ils permettent de comprendre ce que le backend a recu, quel chemin de traitement a ete choisi et pourquoi une demande a echoue, sans exposer les donnees metier. Ils aident au diagnostic local, a l'audit technique et a la preparation d'une future mise en production.

Le backend journalise les requetes HTTP avec la methode, le chemin, le statut et la duree d'execution. Le chat journalise uniquement des metadonnees comme la longueur de la question, la presence d'un mapping, l'intention detectee, le tool selectionne et les erreurs controlees. Le Tool Router journalise le debut, la fin et l'echec d'une execution de tool. Le repository journalise les tentatives de chargement Excel, l'absence de source, la normalisation et les erreurs de mapping.

Les logs ne doivent jamais contenir les lignes d'un fichier Excel, les valeurs des cellules, le contenu complet des questions, le mapping complet ou des resultats Achats detailles. Les seules informations de colonnes autorisees sont les noms logiques ou les noms de colonnes manquantes utiles au diagnostic.

Cette observabilite permet de reperer rapidement un fichier absent, un mapping incomplet, une intention non supportee ou un parametre invalide. Elle prepare aussi la production en donnant une base simple pour suivre les incidents et verifier le comportement du pipeline sans connecter encore Qwen, Hugging Face Transformers ou Microsoft Teams.
