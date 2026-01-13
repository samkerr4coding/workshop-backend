"""
🎂 EXERCICE 5 : Calculer ton âge en jours
==========================================

👉 URL : http://localhost:5000/exercice5/age?ans=13

📚 Ce que tu apprends :
   - Faire des calculs mathématiques
   - Convertir et manipuler des nombres
   - Afficher des résultats de façon sympa

🔍 Le calcul :
   1 an = 365 jours (environ)
   13 ans = 13 × 365 = 4745 jours !

🎯 Défi : Calcule aussi en heures et en minutes !
"""

from flask import Blueprint, request

exercice5 = Blueprint('exercice5', __name__)


@exercice5.route("/age")
def age_en_jours():
    """
    Calcule l'âge en jours, heures et minutes !
    Exemple: /exercice5/age?ans=13
    """
    age = request.args.get("ans", type=int, default=0)

    # Calculs
    jours = age * 365
    heures = jours * 24
    minutes = heures * 60

    return f"""
    <h1>🎂 Ton âge en détail</h1>
    <div style="font-size: 1.3em; line-height: 2;">
        <p>Tu as <strong>{age}</strong> ans, ce qui fait environ :</p>
        <ul>
            <li>📅 <strong>{jours:,}</strong> jours</li>
            <li>⏰ <strong>{heures:,}</strong> heures</li>
            <li>⏱️ <strong>{minutes:,}</strong> minutes</li>
        </ul>
        <p style="color: gray; font-size: 0.8em;">
            (On compte 365 jours par an pour simplifier)
        </p>
    </div>
    <p><a href="/">← Retour à l'accueil</a></p>
    """


# ============================================
# 🎯 DÉFI : Calcule l'année de naissance !
# ============================================
#
# @exercice5.route("/naissance")
# def annee_naissance():
#     age = request.args.get("ans", type=int, default=0)
#     annee_actuelle = 2024
#     annee_naissance = annee_actuelle - age
#     return f"Tu es né(e) en {annee_naissance} !"

