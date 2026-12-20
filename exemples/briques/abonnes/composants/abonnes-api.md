---
titre: abonnes-api (exemple fictif)
resume: API qui porte les dossiers d'abonnés et leurs règles de rattachement
verifie_le: 2026-12-17
---

## En bref

Seule source des dossiers d'abonnés. Elle ne gère ni les prêts ni les amendes,
qu'elle interroge ailleurs.

- Dépôt : `abonnes-api`
- Déploiement : deux instances, derrière la passerelle d'API du réseau
- Dépend de : `prets-api`, `amendes-api`
- Utilisé par : le site des abonnés, l'application d'accueil

## Faits

- [constaté] Si `amendes-api` ne répond pas, le transfert est refusé.
  Source : dépôt `abonnes-api`, `transfert/regles.py`
- [supposé] L'application d'accueil garde les dossiers en cache une heure.
  Source : déduit d'un écart observé à l'écran, 2026-12-08

## Si on le modifie

Le champ `rattachement` est lu par l'application d'accueil : la prévenir avant
d'en changer le format.

## Voir aussi

- [Transfert de dossier abonné](../actes/transfert-de-dossier-abonne.md)
- Chantier : [Transfert en ligne](../../../chantiers/transfert-en-ligne.md)
