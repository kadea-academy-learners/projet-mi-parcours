-- Schéma de la base : rejouable sans erreur (flask --app app init-db).
-- Reprends les tables de ta fiche sujet (voir le brief, « Modèle de données »).
--
-- Exigences du barème (critère 5) :
--   - une clé primaire par table ;
--   - des clés étrangères (FOREIGN KEY ... REFERENCES ...) ;
--   - des contraintes d'unicité, notamment pour qu'un import rejoué ne crée aucun doublon ;
--   - des contraintes CHECK pour les valeurs autorisées (rôles, statuts, devises...).
--
-- Ordre conseillé : on supprime les tables qui dépendent des autres en premier.

DROP TABLE IF EXISTS journal_action;
DROP TABLE IF EXISTS jeton_api;
DROP TABLE IF EXISTS utilisateur;

-- Tables communes à tous les sujets : à compléter selon ta fiche.

CREATE TABLE utilisateur (
    id INTEGER PRIMARY KEY AUTOINCREMENT
    -- À FAIRE : identifiant unique, mot de passe haché, rôle (CHECK), actif, date de création...
);

CREATE TABLE jeton_api (
    id INTEGER PRIMARY KEY AUTOINCREMENT
    -- À FAIRE (module 6) : empreinte du jeton (jamais le jeton en clair), utilisateur, expiration, révocation
);

CREATE TABLE journal_action (
    id INTEGER PRIMARY KEY AUTOINCREMENT
    -- À FAIRE (module 6) : qui (utilisateur), quoi (action), sur quoi, quand
);

-- À FAIRE : les tables propres à ton sujet.
