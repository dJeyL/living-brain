# Règles de la base

Base de connaissances de l'équipe sur son produit. Une fiche traite un sujet.
Ces règles valent pour les agents comme pour les humains.

## Répondre à une question

1. Lire `INDEX.md`, puis ouvrir les fiches dont le résumé touche à la question.
   Si aucune ne convient, chercher par mots-clés dans les fiches et dans
   `glossaire.md`, avec au moins un synonyme.
2. Répondre à partir des fiches et citer leur chemin.
3. Signaler le statut d'un fait quand il n'est ni constaté ni décidé, et toute
   contradiction notée dans « À trancher ».
4. Si la base ne répond pas, le dire : « ce n'est pas documenté ». Une
   hypothèse reste possible, à condition d'être présentée comme telle.

`exemples/` est fictif et `modeles/` est vide de faits : ne jamais s'en servir
pour répondre.

## Où ranger

| Dossier | Une fiche par | Contenu |
|---|---|---|
| `actes/` | acte | règles, statuts, cas particuliers |
| `composants/` | composant | rôle, dépôt, dépendances |
| `flux/` | échange avec un autre système | sens, déclencheur, effet d'une panne |
| `exploitation/` | symptôme | diagnostic, remède |
| `organisation/` | équipe ou sujet | rôle, canal de contact |
| `decisions/` | décision | choix, motif, conséquences |
| `a-trier/` | sujet inclassable | à ranger plus tard par un humain |

Un fait a une seule place ; les autres fiches y renvoient par un lien. Un terme
propre au produit va dans `glossaire.md`.

## Écrire une fiche

- Partir du modèle correspondant dans `modeles/`.
- Nom de fichier en minuscules, sans accent, mots séparés par des tirets :
  `acte-bloque-en-validation.md`. Une décision commence par sa date :
  `2026-01-15-choix-du-format.md`.
- En-tête : `titre`, `resume` (160 caractères au plus, il sert à choisir la
  fiche depuis l'index) et `verifie_le` (`decide_le` pour une décision).
- 150 lignes au plus. Au-delà, découper par sujet.
- Pas de secret ni de donnée client.
- Un nom de personne seulement pour un référent reconnu de son domaine, avec
  son rôle, dans la fiche `organisation/` de ce domaine. Ailleurs, et dans les
  sources, nommer l'équipe ou le rôle.

## Écrire un fait

Dans la section « Faits », une puce par fait, avec son statut et sa source :

```markdown
- [rapporté] Le lot de nuit relance les demandes en erreur.
  Source : conversation avec un développeur, 2026-01-15
```

| Statut | Sens |
|---|---|
| `[constaté]` | vu dans le code, la configuration, un journal ou à l'écran ; la source dit où |
| `[décidé]` | choix acté ; la source renvoie à la décision |
| `[rapporté]` | dit par quelqu'un qui connaît le sujet, ou lu dans une documentation, pas vérifié à la source |
| `[supposé]` | hypothèse, à confirmer |

- Ne jamais relever un statut sans avoir fait la vérification.
- `verifie_le` change quand les faits ont été revérifiés, pas quand la fiche est
  reformulée.
- Un agent n'inscrit pas ses propres déductions comme des faits.

## Contradiction et doute

- Un nouveau fait contredit la fiche : ne rien écraser. Écrire les deux versions
  et leurs sources dans « À trancher ». Un humain choisit.
- Une décision ne se réécrit pas : en écrire une nouvelle, et ajouter à
  l'ancienne un lien vers elle.
- Une question sans réponse va dans « Questions ouvertes » de la fiche.

## Avant de committer

- `INDEX.md` contient une ligne par fiche, triée par chemin dans la section de
  son dossier : `- [titre](chemin) — resume`, les deux textes recopiés de
  l'en-tête.
- `python3 outils/base.py --index` l'écrit, et contrôle toute la base. Sans
  accès à un terminal, ajouter la ligne à la main ; la première d'une section
  remplace « Aucune fiche. ».
- Travailler sur une branche ; un humain relit la merge request.
