---
titre: Transfert de dossier abonné (exemple fictif)
resume: Changer la médiathèque de rattachement d'un abonné, prêts en cours compris
verifie_le: 2026-12-17
---

## En bref

L'abonné déménage et demande à dépendre d'une autre médiathèque. Son dossier
change de rattachement ; ses prêts en cours restent à rendre là où il les a faits.

## Faits

- [constaté] Un transfert est refusé tant qu'une amende est impayée.
  Source : dépôt `abonnes-api`, `transfert/regles.py`
- [décidé] Les réservations sont annulées, pas transférées.
  Source : [décision du 2026-03-04](../../../decisions/2026-03-04-reservations-annulees-au-transfert.md)
- [rapporté] Les abonnés mineurs passent toujours par l'accueil.
  Source : conversation avec un Proxy PO, 2026-12-10

## Statuts

| Statut | Sens | Qui ou quoi le fait avancer |
|---|---|---|
| Demandé | saisi, pas encore contrôlé | le contrôle automatique |
| En attente d'accord | contrôlé, sans objection | la médiathèque d'arrivée |
| Effectué | rattachement changé | personne, statut final |

## À trancher

- Délai de réponse de la médiathèque d'arrivée :
  - [rapporté] 5 jours ouvrés.
    Source : guide d'accueil, version de 2025
  - [rapporté] 10 jours ouvrés.
    Source : conversation avec un agent d'accueil, 2026-12-10

## Questions ouvertes

- Que deviennent les suggestions d'achat de l'abonné ?

## Voir aussi

- [Transfert bloqué en attente d'accord](../exploitation/transfert-bloque-en-attente-d-accord.md)
- Chantier : [Transfert en ligne](../../../chantiers/transfert-en-ligne.md)
