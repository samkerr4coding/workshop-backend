# Quiz de fin — Workshop Backend (niveau collège)

But: vérifier que tu as compris les idées principales. Réponds sans stress, c’est un jeu !

Conseil: relis si besoin `DEFINITIONS.md` et jette un œil aux fichiers d’exercices.

---

## Questions (choisis la bonne réponse)

1) Qu’est-ce que le « backend » ?
- A. Une image sur une page
- B. Le programme côté serveur qui répond au navigateur
- C. Le style (couleurs, boutons) d’un site

2) Quel fichier démarre le serveur dans ce projet ?
- A. exercices/
- B. main.py
- C. templates/index.html

3) Une « route » (ex: /exercice1/hello), c’est…
- A. Un chemin qui appelle une fonction du serveur
- B. Une image
- C. Un fichier texte

4) L’URL http://localhost:5000/ veut dire…
- A. « Va sur Internet »
- B. « Parle au serveur sur mon ordinateur, port 5000 »
- C. « Ouvre un fichier Word »

5) Dans /exercice3/majuscules?texte=bonjour, que veut dire `texte=bonjour` ?
- A. Le nom de la route
- B. Un paramètre appelé `texte` qui vaut `bonjour`
- C. Un mot de passe secret

6) Si tu visites /exercice2/addition?a=2&b=5, quel résultat attends-tu ?
- A. 25
- B. 7
- C. 205

7) Comment inverser une chaîne en Python ?
- A. texte.flip()
- B. texte[::-1]
- C. inverse(texte)

8) Quelle méthode met un texte en MAJUSCULES ?
- A. texte.upper()
- B. texte.big()
- C. texte.majuscules()

9) À quoi sert un environnement virtuel (.venv) ?
- A. À changer la couleur du site
- B. À isoler les dépendances du projet
- C. À accélérer Internet

10) Que signifie l’erreur 404 ?
- A. Le serveur ne démarre pas
- B. La route n’existe pas (adresse introuvable)
- C. Le PC est éteint

11) Après avoir décommenté un exercice dans main.py, il faut… (2 bonnes réponses)
- A. Sauvegarder (Ctrl+S)
- B. Éteindre l’ordi
- C. Rafraîchir la page (F5)

12) Quel port est utilisé par défaut dans ce projet ?
- A. 80
- B. 5000
- C. 2024

---

## Mini questions pratiques

13) On visite /exercice4/inverser?texte=radar. Que renvoie le serveur pour le texte inversé ?
- A. radar
- B. radar (et c’est un palindrome)
- C. radax

14) On visite /exercice5/age?ans=10. Combien de jours environ ?
- A. 10 jours
- B. 365 jours
- C. 3650 jours

15) Vrai ou Faux: JSON est un format pour échanger des données texte.
- A. Vrai
- B. Faux

---

## Réponses (corrigé)
1) B — Le programme côté serveur qui répond au navigateur
2) B — main.py
3) A — Un chemin qui appelle une fonction du serveur
4) B — « Parle au serveur sur mon ordinateur, port 5000 »
5) B — Un paramètre `texte` qui vaut `bonjour`
6) B — 7
7) B — texte[::-1]
8) A — texte.upper()
9) B — Isoler les dépendances du projet
10) B — Route/adresse introuvable
11) A et C — Sauvegarder, puis rafraîchir
12) B — 5000
13) B — « radar » (et c’est un palindrome)
14) C — 3650 jours (≈ 10 × 365)
15) A — Vrai

Bravo d’être arrivé jusqu’ici ! Si tu veux aller plus loin, invente une nouvelle route qui dit bonjour à ton prénom: `/bonjour?nom=…`.

