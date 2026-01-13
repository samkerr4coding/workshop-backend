"""
🔄 EXERCICE 4 : Inverser un texte
==================================

👉 URL : http://localhost:5000/exercice4/inverser?texte=python

📚 Ce que tu apprends :
   - L'astuce Python [::-1] pour inverser
   - Les "slices" (découpage) en Python

🔍 Comment ça marche [::-1] ?
   texte = "python"
   texte[0]    → 'p' (1ère lettre)
   texte[-1]   → 'n' (dernière lettre)
   texte[::-1] → 'nohtyp' (tout à l'envers !)

🎯 Défi : Détecte si c'est un palindrome !
   (Un palindrome se lit pareil dans les deux sens : "kayak", "radar")
"""

from flask import Blueprint, request

exercice4 = Blueprint('exercice4', __name__)


@exercice4.route("/inverser")
def inverser():
    """
    Inverse le texte
    Exemple: /exercice4/inverser?texte=python → nohtyp
    """
    texte = request.args.get("texte", default="")

    # L'astuce Python pour inverser : [::-1]
    texte_inverse = texte[::-1]

    # Bonus : on vérifie si c'est un palindrome
    est_palindrome = texte.lower() == texte_inverse.lower()

    message_palindrome = ""
    if est_palindrome and len(texte) > 0:
        message_palindrome = "<p style='color: gold; font-size: 1.5em;'>⭐ C'est un palindrome !</p>"

    return f"""
    <h1>🔄 Inverser du texte</h1>
    <p>Texte original : <strong>{texte}</strong></p>
    <p>Texte inversé : <strong style="color: blue;">{texte_inverse}</strong></p>
    {message_palindrome}
    <p><a href="/">← Retour à l'accueil</a></p>
    """


# ============================================
# 🎯 DÉFI : Compte les lettres !
# ============================================
#
# @exercice4.route("/compter")
# def compter():
#     texte = request.args.get("texte", default="")
#     nombre_lettres = len(texte)  # len() = longueur
#     return f"Le mot '{texte}' contient {nombre_lettres} lettres"

