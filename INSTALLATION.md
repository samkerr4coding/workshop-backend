# Installation (Windows + PyCharm)

Public visé: collégiens (débutants). Suis chaque étape calmement, une par une.

## 1) Préparer l'ordinateur
- Installer Python 3.10 ou plus récent depuis le site officiel: https://www.python.org/downloads/
- Ouvrir le projet dans PyCharm (ou un autre éditeur), puis afficher un terminal.

## 2) Créer l'environnement virtuel (le "bac à sable" du projet)
Dans un terminal Windows (cmd.exe) ouvert à la racine du projet:

```bat
py -m venv .venv
```

Activer l'environnement virtuel:

```bat
.venv\Scripts\activate
```

(Le terminal affiche maintenant (.venv) au début de la ligne.)

## 3) Installer les dépendances
S'il existe un fichier `requirements.txt`, utilise:

```bat
pip install -r requirements.txt
```

Sinon, installe Flask directement:

```bat
pip install flask
```

Optionnel: mettre pip à jour

```bat
pip install -U pip
```

## 4) Lancer le serveur
Dans le même terminal activé:

```bat
python main.py
```

Ouvrir le navigateur à l'adresse:
- http://localhost:5000/

Arrêter le serveur: appuie sur `Ctrl + C` dans le terminal.

## 5) Conseils pour PyCharm
- Si PyCharm demande l'interpréteur Python, choisis celui de `.venv`.
- Pour relancer vite: clic droit sur `main.py` → Run.
- Si tu modifies le code, sauvegarde (Ctrl+S) puis rafraîchis la page (F5).

## 6) Prochaines étapes
- Ouvre `EXERCICES.md` et débloque l'exercice 1 en premier.
- Lis les définitions simples dans `DEFINITIONS.md`.
- En cas de blocage, regarde `AIDE.md`.

