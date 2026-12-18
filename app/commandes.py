"""Commandes en terminal.

Le brief l'exige : aucun compte administrateur par défaut. Il se crée ici, par une commande :
    flask --app app creer-admin
"""

import click


@click.command("creer-admin")
def creer_admin_command():
    """Crée un compte administrateur."""
    # À FAIRE (module 6) :
    #   1. demander l'identifiant et le mot de passe (click.prompt avec hide_input=True) ;
    #   2. refuser un mot de passe de moins de 10 caractères ;
    #   3. hacher avec werkzeug.security.generate_password_hash ;
    #   4. insérer l'utilisateur avec le rôle administrateur (requête paramétrée).
    raise click.ClickException("Commande pas encore réalisée.")


def init_app(app):
    app.cli.add_command(creer_admin_command)
