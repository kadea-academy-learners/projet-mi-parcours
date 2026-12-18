"""Inscription, connexion et déconnexion.

Rappels du brief (critère 4, authentification et droits) :
- mots de passe hachés avec generate_password_hash, 10 caractères au minimum ;
- message d'échec identique que le compte existe ou non ;
- blocage temporaire après 5 échecs ;
- droits vérifiés côté serveur sur chaque route (403), pas seulement en cachant un bouton.
"""

from flask import Blueprint

bp = Blueprint("auth", __name__, url_prefix="/auth")

# À FAIRE (module 6) : routes /auth/inscription, /auth/connexion, /auth/deconnexion
# et un décorateur qui vérifie le rôle de l'utilisateur connecté.
