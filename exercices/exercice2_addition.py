"""
🧮 EXERCICE 2 : Addition de deux nombres
=========================================

👉 URL : http://localhost:5000/exercice2/addition?a=5&b=3

📚 Ce que tu apprends :
   - Récupérer des paramètres depuis l'URL
   - Faire un calcul côté serveur
   - Renvoyer le résultat

🔍 Comprendre l'URL :
   /exercice2/addition?a=5&b=3
   │                   │ │ │ │
   │                   │ │ │ └─ valeur de b
   │                   │ │ └─── nom du 2ème paramètre
   │                   │ └───── séparateur &
   │                   └─────── a=5 (1er paramètre)
   └───────────────────────────── la route

🎯 Défi : Crée une route /soustraction !
"""

from flask import Blueprint, request

exercice2 = Blueprint('exercice2', __name__)


@exercice2.route("/addition")
def addition():
    """
    Additionne deux nombres passés dans l'URL
    Exemple: /exercice2/addition?a=5&b=3 → renvoie 8
    """
    # On récupère les paramètres depuis l'URL
    # request.args.get() permet de lire ?a=5&b=3
    nombre1 = request.args.get("a", type=int, default=0)
    nombre2 = request.args.get("b", type=int, default=0)

    # On fait le calcul
    resultat = nombre1 + nombre2

    # On renvoie la réponse
    return f"""
    <h1>🧮 Calculatrice - Addition</h1>
    <p style="font-size: 2em;">{nombre1} + {nombre2} = <strong>{resultat}</strong></p>
    <p><a href="/">← Retour à l'accueil</a></p>
    """


# ============================================
# 🎯 DÉFI : Crée une soustraction !
# ============================================
# Décommente et complète le code ci-dessous :
#
# @exercice2.route("/soustraction")
# def soustraction():
#     nombre1 = request.args.get("a", type=int, default=0)
#     nombre2 = request.args.get("b", type=int, default=0)
#
#     resultat = ???  # À toi de compléter !
#
#     return f"{nombre1} - {nombre2} = {resultat}"

