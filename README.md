# 🎮 Workshop Backend pour Collégiens

## 📚 Guides utiles
- Installation pas à pas : [INSTALLATION.md](INSTALLATION.md)
- Parcours des exercices : [EXERCICES.md](EXERCICES.md)
- Définitions (glossaire) : [DEFINITIONS.md](DEFINITIONS.md)
- Aide et dépannage : [AIDE.md](AIDE.md)
- Guide animateur : [GUIDE_ANIMATEUR.md](GUIDE_ANIMATEUR.md)
- Quiz final : [QUIZ.md](QUIZ.md)

---

## 🎯 Objectif
Apprendre à créer un **serveur web** en débloquant les exercices un par un !

---

## 📁 Structure du projet

```
workshop-backend/
├── main.py                      ← Serveur principal (à modifier !)
├── requirements.txt             ← Dépendances
├── README.md                    ← Ce fichier
├── templates/
│   └── index.html               ← Page d'accueil du dojo
└── exercices/
    ├── exercice1_hello.py       ← 🌍 Hello World
    ├── exercice2_addition.py    ← 🧮 Addition
    ├── exercice3_majuscules.py  ← ✨ Majuscules
    ├── exercice4_inverser.py    ← 🔄 Inverser texte
    └── exercice5_age.py         ← 🎂 Âge en jours
```

---

## 🚀 Installation (5 minutes)

### Étape 1 : Ouvrir un terminal
Clique droit dans le dossier → "Ouvrir dans le terminal"

### Étape 2 : Installer Flask
```
pip install flask
```

### Étape 3 : Lancer le serveur
```
python main.py
```

### Étape 4 : Ouvrir le navigateur
Va sur : **http://localhost:5000/**

---

## 🎮 Comment jouer au Dojo ?

### Principe
Les exercices sont **bloqués** au départ. Tu dois les débloquer un par un !

### Pour débloquer un exercice :

1. **Ouvre** le fichier `main.py`
2. **Trouve** la section de l'exercice (ex: `EXERCICE 1`)
3. **Enlève les `#`** devant les 2 lignes de code
4. **Sauvegarde** avec `Ctrl + S`
5. **Rafraîchis** la page avec `F5`
6. **Clique** sur le lien pour tester !

### Exemple : Débloquer l'exercice 1

**Avant :**
```python
# from exercices.exercice1_hello import exercice1
# app.register_blueprint(exercice1, url_prefix='/exercice1')
```

**Après :**
```python
from exercices.exercice1_hello import exercice1
app.register_blueprint(exercice1, url_prefix='/exercice1')
```

---

## 🎯 Les Exercices

| # | Exercice | URL | Ce que tu apprends |
|---|----------|-----|---------------------|
| 1 | 🌍 Hello World | `/exercice1/hello` | Créer une route |
| 2 | 🧮 Addition | `/exercice2/addition?a=5&b=3` | Paramètres URL |
| 3 | ✨ Majuscules | `/exercice3/majuscules?texte=bonjour` | Manipuler du texte |
| 4 | 🔄 Inverser | `/exercice4/inverser?texte=python` | Astuces Python |
| 5 | 🎂 Âge en jours | `/exercice5/age?ans=13` | Faire des calculs |

---

## 🏆 Défis Bonus

Une fois un exercice débloqué, ouvre son fichier dans `exercices/` pour trouver un **défi bonus** commenté à la fin !

---

## ❓ Problèmes fréquents

| Problème | Solution |
|----------|----------|
| `ModuleNotFoundError: flask` | Lance `pip install flask` |
| L'exercice ne marche pas | Vérifie que tu as bien enlevé les `#` |
| `Address already in use` | Ferme l'autre terminal avec `Ctrl+C` |
| Rien ne change après modif | Sauvegarde (`Ctrl+S`) et rafraîchis (`F5`) |

---

## 🎉 Bravo !

Quand tu as débloqué les 5 exercices, tu as compris les bases du développement backend ! 🚀
