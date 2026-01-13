"""
🎮 WORKSHOP BACKEND - Serveur Principal
========================================

👋 Bienvenue dans le Dojo Backend !

📋 INSTRUCTIONS :
   1. Lance le serveur : python main.py
   2. Ouvre http://localhost:5000/ dans ton navigateur
   3. Décommente les exercices un par un (enlève les #)
   4. Sauvegarde (Ctrl+S) et rafraîchis la page (F5)

🎯 OBJECTIF : Débloquer tous les exercices !
"""

from flask import Flask, render_template

app = Flask(__name__)


# ============================================
# 📚 PAGE D'ACCUEIL - Documentation du Dojo
# ============================================
@app.route("/")
def accueil():
    return render_template("index.html")


# ============================================
# 📦 EXERCICES À DÉBLOQUER
# ============================================
# Décommente les exercices un par un en enlevant les # devant chaque ligne !


# ============================================
# 🌍 EXERCICE 1 : Hello World
# ============================================
# Pour débloquer, enlève les # des 2 lignes ci-dessous :

# from exercices.exercice1_hello import exercice1
# app.register_blueprint(exercice1, url_prefix='/exercice1')


# ============================================
# 🧮 EXERCICE 2 : Addition
# ============================================
# Pour débloquer, enlève les # des 2 lignes ci-dessous :

# from exercices.exercice2_addition import exercice2
# app.register_blueprint(exercice2, url_prefix='/exercice2')


# ============================================
# ✨ EXERCICE 3 : Majuscules
# ============================================
# Pour débloquer, enlève les # des 2 lignes ci-dessous :

# from exercices.exercice3_majuscules import exercice3
# app.register_blueprint(exercice3, url_prefix='/exercice3')


# ============================================
# 🔄 EXERCICE 4 : Inverser
# ============================================
# Pour débloquer, enlève les # des 2 lignes ci-dessous :

# from exercices.exercice4_inverser import exercice4
# app.register_blueprint(exercice4, url_prefix='/exercice4')


# ============================================
# 🎂 EXERCICE 5 : Âge en jours
# ============================================
# Pour débloquer, enlève les # des 2 lignes ci-dessous :

# from exercices.exercice5_age import exercice5
# app.register_blueprint(exercice5, url_prefix='/exercice5')


# ============================================
# 🏃 Démarrage du serveur
# ============================================
if __name__ == "__main__":
    print("=" * 60)
    print("🎮 WORKSHOP BACKEND - Serveur démarré !")
    print("=" * 60)
    print()
    print("📍 Ouvre ton navigateur : http://localhost:5000/")
    print()
    print("📋 Pour avancer dans le Dojo :")
    print("   1. Ouvre main.py")
    print("   2. Décommente un exercice (enlève les #)")
    print("   3. Sauvegarde (Ctrl+S)")
    print("   4. Rafraîchis la page (F5)")
    print()
    print("📁 Structure :")
    print("   main.py                     ← Tu es ici !")
    print("   templates/index.html        ← Page d'accueil")
    print("   exercices/                  ← Les exercices")
    print()
    print("⏹️  Pour arrêter : Ctrl + C")
    print("=" * 60)

    app.run(debug=True)
