---
titre: Transfert en ligne (exemple fictif)
resume: Laisser l'abonné demander son transfert depuis le site, sans passer à l'accueil
etat: en spécification
verifie_le: 2026-12-10
---

## En bref

L'abonné qui déménage pourra demander son transfert depuis le site des abonnés.
Les règles du transfert ne changent pas : seul le point d'entrée s'ajoute.

- Porteur : équipe Site
- Suivi : epic BIB-412
- Briques : `site`, `abonnes`

## Périmètre

- Compris : la demande de transfert et le suivi de son statut sur le site.
- Exclus : le changement d'adresse, traité à part.

## Faits

Ce qui est prévu, pas ce qui existe.

- [rapporté] Le site appellera l'opération de transfert existante
  d'`abonnes-api`, sans règle nouvelle.
  Source : compte rendu du comité produit, 2026-11-26

## Questions ouvertes

- Les abonnés mineurs pourront-ils faire la demande en ligne ?

## Fiches touchées

À revérifier à la livraison. Chacune renvoie ici tant que le chantier est ouvert.

- [Transfert de dossier abonné](../briques/abonnes/actes/transfert-de-dossier-abonne.md)
- [abonnes-api](../briques/abonnes/composants/abonnes-api.md)
