"""
✨ EXERCICE 3 : Transformer du texte en MAJUSCULES
===================================================

👉 URL : http://localhost:5000/exercice3/majuscules?texte=bonjour

📚 Ce que tu apprends :
   - Récupérer du texte depuis l'URL
   - Utiliser les méthodes Python sur les strings
   - .upper() → MAJUSCULES
   - .lower() → minuscules
   - .title() → Première Lettre En Majuscule

🎯 Défi : Crée une route /minuscules !
"""

from flask import Blueprint, request

exercice3 = Blueprint('exercice3', __name__)


@exercice3.route("/majuscules")
def majuscules():
    """
    Transforme le texte en MAJUSCULES
    Exemple: /exercice3/majuscules?texte=bonjour → BONJOUR
    """
    # On récupère le texte depuis l'URL
    texte = request.args.get("texte", default="")

    # On transforme en majuscules avec .upper()
    texte_transforme = texte.upper()

    return f"""
    <h1>✨ Transformation de texte</h1>
    <p>Texte original : <strong>{texte}</strong></p>
    <p>En majuscules : <strong style="color: green;">{texte_transforme}</strong></p>
    <p><a href="/">← Retour à l'accueil</a></p>
    """


# ============================================
# 🎯 DÉFI : Crée d'autres transformations !
# ============================================
#
# @exercice3.route("/minuscules")
# def minuscules():
#     texte = request.args.get("texte", default="")
#     texte_transforme = texte.lower()  # .lower() = minuscules
#     return f"Résultat : {texte_transforme}"
#
# @exercice3.route("/titre")
# def titre():
#     texte = request.args.get("texte", default="")
#     texte_transforme = texte.title()  # .title() = Chaque Mot Commence Par Majuscule
#     return f"Résultat : {texte_transforme}"

