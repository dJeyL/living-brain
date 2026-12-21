# Règles de la base

Base de connaissances de l'équipe sur son produit. Une fiche traite un sujet.
Ces règles valent pour les agents comme pour les humains.

## Répondre à une question

1. Lire `INDEX.md`, puis ouvrir les fiches dont le résumé touche à la question,
   dans la section de la brique concernée et dans « Transverse ». Si aucune ne
   convient, chercher par mots-clés dans les fiches et dans
   `glossaire.md`, avec au moins un synonyme.
2. Répondre à partir des fiches et citer leur chemin.
3. Signaler le statut d'un fait quand il n'est ni constaté ni décidé, et toute
   contradiction notée dans « À trancher ».
4. Si la base ne répond pas, le dire : « ce n'est pas documenté ». Une
   hypothèse reste possible, à condition d'être présentée comme telle.
5. Ne jamais décrire le fonctionnement actuel à partir d'une fiche de
   `chantiers/` : elle dit ce qui est prévu. Si un chantier ouvert touche la
   question, le signaler avec son état.

`exemples/` est fictif et `modeles/` est vide de faits : ne jamais s'en servir
pour répondre.

## Où ranger

Le produit est découpé en briques, déclarées dans `briques/README.md`. Une
fiche propre à une brique va dans `briques/<brique>/<dossier>/`, une fiche qui
en concerne plusieurs ou aucune dans `<dossier>/` à la racine. En cas de doute,
la brique est celle dont le dépôt porte le comportement décrit. Une brique
absente du tableau y est déclarée avant sa première fiche.

| Dossier | Une fiche par | Contenu |
|---|---|---|
| `actes/` | acte | règles, statuts, cas particuliers |
| `composants/` | composant | rôle, dépôt, dépendances |
| `flux/` | échange avec un autre système | sens, déclencheur, effet d'une panne |
| `exploitation/` | symptôme | diagnostic, remède |
| `organisation/` | équipe ou sujet | rôle, canal de contact |
| `decisions/` | décision | choix, motif, conséquences |
| `chantiers/` | chantier engagé | objectif, périmètre, état, fiches touchées |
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
- Un fait existant que quelqu'un a vérifié depuis se confirme sur place : nouveau
  statut, nouvelle source. Ce n'est pas une contradiction.
- `verifie_le`, à la création, est la date de la source la plus ancienne : celle
  du jour pour une conversation, celle de la page pour un document (celle du
  jour si elle est inconnue, et la source le dit). Il change ensuite quand tous
  les faits ont été revérifiés, pas quand la fiche est complétée ou reformulée.
  Pour un chantier, un point d'avancement vaut vérification.
- Un agent n'inscrit pas ses propres déductions comme des faits.

## Contradiction et doute

- Un nouveau fait contredit la fiche : ne rien écraser. L'ancien fait quitte
  « Faits » pour « À trancher », avec son statut et sa source, à côté du
  nouveau. Un humain choisit :

  ```markdown
  ## À trancher

  - Relance des demandes en erreur :
    - [rapporté] Par le lot de nuit.
      Source : guide d'exploitation, version de 2025
    - [constaté] À la main seulement.
      Source : dépôt `lots`, `relance.py`
  ```

- Une fois le point tranché, la version retenue revient dans « Faits » avec sa
  source, et le point disparaît. L'historique git garde l'autre version.
- Une décision ne se réécrit pas : en écrire une nouvelle, ajouter à
  l'ancienne un lien vers elle, et faire commencer son `resume` par « Remplacée
  le AAAA-MM-JJ. », à la date de la nouvelle, quitte à raccourcir la suite pour
  tenir en 160 caractères. Le reste de l'ancienne ne change pas.
- Une décision qui en remplace une autre met à jour les faits `[décidé]` qui
  citaient l'ancienne : nouveau texte, source vers la nouvelle décision, sans
  passer par « À trancher ». Un fait d'un autre statut qu'elle contredit va
  dans « À trancher », face à elle : le produit ne suit peut-être pas encore.
  Si elle ne vaut que pour un chantier, les fiches de l'existant ne changent
  pas.
- Une question sans réponse va dans « Questions ouvertes » de la fiche.

## Chantiers

Un chantier est un changement engagé : il a un porteur (équipe ou rôle) et une
trace (epic, décision, compte rendu). Une idée sans porteur n'en est pas un.

| État (`etat`) | Sens | Revérifier après |
|---|---|---|
| `envisagé` | engagé, pas commencé | 90 jours |
| `en spécification` | contours en discussion : la fiche bouge encore | 30 jours |
| `en développement` | contours arrêtés, réalisation en cours | 60 jours |
| `livré` | en production | — |
| `abandonné` | arrêté | — |

- Les faits d'un chantier décrivent le futur : même `[décidé]`, ils ne disent
  rien du produit d'aujourd'hui, et n'entrent pas dans les fiches de l'existant.
  Une décision prise pour un chantier a sa fiche dans `decisions/`.
- Tant que le chantier est ouvert, chaque fiche de sa section « Fiches
  touchées » le cite dans « Voir aussi ».
- À la livraison, revérifier chaque fait sur le produit livré et le reporter en
  `[constaté]` dans les fiches de l'existant ; puis passer à `livré` et remplir
  « Clôture ». Un chantier abandonné garde sa fiche, avec son motif dans
  « Clôture ».

## Avant de committer

- `INDEX.md` contient une ligne par fiche, triée par chemin, sous sa brique
  (ou « Transverse ») et son dossier : `- [titre](chemin) — resume`, les deux
  textes recopiés de l'en-tête. Pour un chantier, l'état précède le résumé
  entre parenthèses.
- `python3 outils/base.py --index` (`python` sous Windows) l'écrit, et
  contrôle toute la base. Ajouter ensuite `INDEX.md` au commit : le hook
  contrôle ce qui est committé. Sans accès à un terminal, ajouter la ligne à la
  main ; la première d'une section remplace « Aucune fiche. ».
- Travailler sur une branche ; un humain relit la merge request.
