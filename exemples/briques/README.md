# Briques (exemple fictif)

Les briques du produit : un front, une API, tout ensemble de dépôts livré et
exploité à part. Chacune a ici son dossier, qui reprend les dossiers de la
racine (`actes/`, `composants/`, `exploitation/`…). Ce qui concerne plusieurs
briques, ou aucune, reste à la racine.

Une brique se déclare dans ce tableau avant de recevoir sa première fiche : le
contrôle refuse un dossier non déclaré. Son nom suit la règle des noms de
fichier, et le rôle est repris dans `INDEX.md`.

| Brique | Rôle | Dépôts |
|---|---|---|
| `abonnes` | Dossiers d'abonnés et règles de rattachement | `abonnes-api` |
| `prets` | Prêts, réservations et rappels aux abonnés | `prets-api` |
| `site` | Site des abonnés | `site-abonnes` |
| `accueil` | Application d'accueil des médiathèques | `accueil-app` |
