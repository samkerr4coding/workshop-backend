# Parcours des exercices (pas à pas)

Public: collégiens (débutants). Objectif: débloquer les 5 exercices un par un pour découvrir le backend.

Principe général:
- Ouvre `main.py`.
- Pour chaque exercice, enlève les `#` devant 2 lignes (import + register_blueprint).
- Sauvegarde (`Ctrl + S`), puis rafraîchis la page (`F5`).
- Va sur l’URL indiquée pour tester.

Astuce: garde le terminal ouvert pour voir les messages du serveur.

---

## 1) 🌍 Hello World
- Débloque l’exercice 1 dans `main.py` (2 lignes à décommenter).
- Ouvre dans le navigateur:
  - http://localhost:5000/exercice1/hello
- Ce que tu apprends: créer une route (adresse du serveur) qui renvoie un texte.
- Mini-défis:
  - Change le message.
  - Crée une nouvelle route `/bonjour` qui dit « Salut ! »

---

## 2) 🧮 Addition
- Débloque l’exercice 2 dans `main.py`.
- Teste dans le navigateur:
  - http://localhost:5000/exercice2/addition?a=5&b=3
- Ce que tu apprends: lire des paramètres dans l’URL (`a` et `b`) et renvoyer un résultat.
- Mini-défis:
  - Ajoute une route `/soustraction` (même logique, mais `a - b`).
  - Teste avec d’autres nombres.

---

## 3) ✨ Majuscules
- Débloque l’exercice 3 dans `main.py`.
- Teste:
  - http://localhost:5000/exercice3/majuscules?texte=bonjour
- Ce que tu apprends: transformer du texte côté serveur (`.upper()`, `.lower()`, `.title()`).
- Mini-défis:
  - Ajoute `/minuscules` et `/titre` (inspiré des commentaires dans le code).

---

## 4) 🔄 Inverser
- Débloque l’exercice 4 dans `main.py`.
- Teste:
  - http://localhost:5000/exercice4/inverser?texte=python
- Ce que tu apprends: l’astuce `[::-1]` pour inverser une chaîne.
- Mini-défis:
  - Indique si le mot est un palindrome (déjà montré dans le code!).
  - Crée `/compter` qui renvoie le nombre de lettres.

---

## 5) 🎂 Âge en jours
- Débloque l’exercice 5 dans `main.py`.
- Teste:
  - http://localhost:5000/exercice5/age?ans=13
- Ce que tu apprends: faire des calculs et présenter un résultat clair.
- Mini-défis:
  - Ajoute une route `/naissance` qui calcule l’année de naissance.

---

## ✅ Fin du parcours — passe le quiz !
- Bravo d’être arrivé ici ! Pour vérifier ce que tu as retenu, fais le quiz:
  - Quiz final: [QUIZ.md](QUIZ.md)
- Conseils:
  - Fais-le en binôme et discutez chaque réponse (10–15 minutes).
  - Utilise `DEFINITIONS.md` en aide-mémoire.
  - Corrige ensuite avec le corrigé à la fin du quiz.

