"""
🌍 EXERCICE 1 : Hello World !
==============================

👉 URL : http://localhost:5000/exercice1/hello

📚 Ce que tu apprends :
   - Créer une route (endpoint)
   - Renvoyer du texte au navigateur

🎯 Défi : Modifie le message de bienvenue !
"""

from flask import Blueprint

# On crée un "blueprint" (un mini-module pour Flask)
exercice1 = Blueprint('exercice1', __name__)


@exercice1.route("/hello")
def hello():
    """
    Cette fonction est appelée quand quelqu'un visite /exercice1/hello
    Elle renvoie simplement un texte !
    """
    return "👋 Hello World! Bienvenue sur mon premier serveur !"


# ============================================
# 🎯 DÉFI : Crée une nouvelle route !
# ============================================
# Décommente le code ci-dessous et modifie-le :
#
# @exercice1.route("/bonjour")
# def bonjour():
#     return "Salut ! Comment ça va ?"

