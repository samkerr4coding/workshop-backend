# Guide animateur — Workshop Backend (Flask)

Public: collégiens, tout débutants. Durée: 60 à 90 min. Objectif: démystifier le "serveur" et manipuler 5 routes simples.

## Objectifs pédagogiques
- Comprendre les rôles: client (navigateur) ↔ serveur (backend).
- Découvrir route, requête, réponse.
- S’entraîner à lire/relire un message d’erreur calmement.
- Débloquer 5 petits exercices guidés.

## Métaphore utile: le restaurant
- Client: la personne qui commande (navigateur).
- Serveur: celui qui prend la commande et apporte le plat (backend).
- Menu: la liste des routes (les adresses, ex: `/exercice1/hello`).
- Commande: requête envoyée au serveur.
- Plat: réponse renvoyée au client.

## Préparation (10 min)
- Ouvrir le projet, créer/activer `.venv`, installer Flask (voir `INSTALLATION.md`).
- Lancer `python main.py` et tester http://localhost:5000/.
- Vérifier qu’un exercice s’active en décommentant 2 lignes dans `main.py`.

## Déroulé conseillé (60–90 min)
- 0–10 min: brise-glace « C’est quoi un serveur ? » + métaphore du resto.
- 10–20 min: installation/démarrage, ouverture de la page d’accueil.
- 20–35 min: Ex.1 Hello → montrer le cycle: décommenter, sauvegarder, rafraîchir.
- 35–55 min: Ex.2 Addition → expliquer paramètres dans l’URL.
- 55–70 min: Ex.3–4 sur le texte (au rythme du groupe).
- 70–80 min: Ex.5 calculs + petite récap collective.
- 80–90 min: Quiz final en binôme (10 min) puis correction collective (voir [QUIZ.md](QUIZ.md)).

## Posture et inclusion
- Valoriser chaque réussite, même minuscule. L’erreur est un indice.
- Pair programming: un "pilote" tape, un "navigateur" lit/relit. On alterne.
- Donner des mini-défis facultatifs pour les plus rapides.

## Dépannage express
- Module Flask introuvable → activer `.venv` puis `pip install flask`.
- 404 → l’exercice est-il décommenté ? URL exacte ?
- Rien ne change → bien sauvegardé ? F5 ? Serveur toujours en route ?
- Port occupé → relancer, ou changer de port dans `main.py` (`app.run(..., port=5001)`).

## Évaluation légère
- Chaque binôme explique une route avec ses mots.
- Mini-quiz (3 questions): backend, route, paramètre.

## Clôture
- Lancer le quiz (5–10 min) → [QUIZ.md](QUIZ.md), puis corriger ensemble.
- Demander un tour de table: « Ce que j’ai appris », « Ce que je veux essayer ensuite ».
- Proposer des suites possibles (mini-projet perso, route bonus, etc.).

