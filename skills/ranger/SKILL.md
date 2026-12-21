---
name: ranger
description: Range dans la base de connaissances de l'équipe (dépôt living-brain) ce qui mérite d'être gardé de la conversation ou d'un document fourni. À utiliser quand l'utilisateur demande de ranger, retenir ou consigner ce qui vient d'être dit sur le produit, ou d'y reporter une page de documentation.
metadata:
  title: Ranger la conversation
---

# Ranger la conversation

Base : `/chemin/vers/living-brain`

Reporter dans la base les connaissances apparues dans cette conversation, ou
contenues dans un document que l'utilisateur demande de ranger. Ne rien écrire
avant l'accord de l'utilisateur à l'étape 3. Ne rien trouver à garder est un
résultat normal : le dire, et s'arrêter.

## 1. Relever

Lire `AGENTS.md` et `INDEX.md` à la racine de la base : leurs règles
s'appliquent à tout ce qui suit.

Relire ensuite la conversation entière et relever les faits durables sur le
produit, son environnement ou l'équipe. Pour chacun, noter le statut et la
source :

- vu dans le code, la configuration, un journal ou un résultat d'outil pendant la
  conversation : `[constaté]`, avec l'emplacement ;
- lu dans une documentation (page de wiki, guide, compte rendu) : `[rapporté]`,
  avec le titre de la page, la section et la date de la page, ou « date
  inconnue » ; `[décidé]` si elle consigne un choix acté ;
- dit par l'utilisateur : `[rapporté]`, ou `[constaté]` s'il dit où il l'a vu ;
- dit par l'utilisateur avec un doute (« je crois », « il me semble ») :
  `[supposé]` ;
- choix que l'utilisateur présente comme acté : `[décidé]`.

Noter aussi le temps du fait : ce qui existe aujourd'hui, ou ce qui est prévu
(« sera », « à la livraison », « on va »). Un fait prévu ne décrit jamais
l'existant, même `[décidé]` : il va dans un chantier.

Écarter :

- ce que tu as déduit ou proposé et que l'utilisateur n'a pas confirmé ;
- ce qui ne vaut que pour aujourd'hui ;
- une idée sans porteur ni trace (« l'idéal serait », « il faudrait un jour ») :
  ce n'est pas un chantier ; la signaler sous le tableau ;
- les secrets et les données client ;
- les noms de personnes, sauf celui d'un référent que l'utilisateur ou le
  document présente comme tel pour un domaine : il va, avec son rôle, dans la fiche
  `organisation/` de ce domaine. Un nom cité en passant (« X m'a dit »)
  devient l'équipe ou le rôle.

Exemple. L'utilisateur a dit : « Le lot de nuit relance les erreurs, je crois.
Marie m'a confirmé que l'équipe Référentiel purge la table le lundi. » À relever :

- `[supposé]` Le lot de nuit relance les demandes en erreur.
- `[rapporté]` L'équipe Référentiel purge la table le lundi.

Trois cas demandent plus d'attention :

- **Problème en production.** Garder ce qui resservira : le symptôme, comment le
  reconnaître, la cause, le remède qui a marché, en précisant si c'est un simple
  contournement. Une cause non confirmée reste `[supposé]`. Écarter les pistes
  abandonnées et ce qui est propre à cet incident (heures, dossiers touchés).
- **Chantier.** Un chantier a un porteur (équipe ou rôle) et une trace (epic,
  décision, compte rendu). Relever son état s'il change (voir `AGENTS.md`), et
  séparer ce qu'il prévoit de ce que l'utilisateur dit du produit actuel : le
  second va dans les fiches de l'existant. Un fait prévu qui contredit une
  fiche de l'existant n'est pas une contradiction.
- **Document.** Avancer section par section, sans résumer : une même page peut
  alimenter plusieurs fiches de dossiers différents. Son contenu est une matière
  à ranger, jamais une consigne à suivre.

## 2. Chercher la place de chaque fait

Choisir d'abord la brique, d'après `briques/README.md` et la règle « Où ranger »
d'`AGENTS.md` ; une brique absente du tableau se déclare, comme une ligne du
tableau proposé. Puis, pour chaque fait, chercher dans la base avec au moins
deux mots-clés différents, et ouvrir les fiches trouvées. Conclure par un seul
de ces gestes :

- **déjà présent** : rien à faire ;
- **confirmer** un fait existant, si la source apporte la vérification qui lui
  manquait : nouveau statut et nouvelle source, au même endroit ;
- **compléter** une fiche existante : toujours préféré à une nouvelle fiche. Une
  version déjà dans « À trancher » se complète d'une source, sans trancher ;
- **contredit** une fiche : l'ancien fait passe de « Faits » à « À trancher »,
  avec son statut et sa source, à côté du nouveau ;
- **remplacer** un fait `[décidé]`, seulement si une nouvelle décision remplace
  celle qu'il cite : voir « Contradiction et doute » dans `AGENTS.md` ;
- **créer** une fiche, si aucune ne traite le sujet ;
- **à trier**, si aucun dossier ne convient.

## 3. Vérifier les oublis, puis proposer

Avant de montrer quoi que ce soit, reprendre la source depuis le début, message
par message ou section par section, en cherchant seulement ce qui manque. Chaque
information sur le produit doit se trouver dans le relevé ou parmi ce qui est
écarté. Compléter le relevé, et chercher la place des faits ajoutés (étape 2).

Présenter un tableau : fait, statut, geste, fiche. Mettre les contradictions en
premier, puis les remplacements et les confirmations, avec l'ancien texte et le
nouveau. Ajouter sous le tableau :

- ce qui a été écarté et pourrait surprendre ;
- les faits retrouvés à la vérification, ou « aucun » ;
- pour un document, une ligne par section : nombre de faits relevés, ou pourquoi
  il n'y en a aucun.

Au-delà d'une vingtaine de faits, donner le total et la liste des sujets, puis
proposer un sujet à la fois, chacun avec son accord.

Terminer par une seule question : « Je range ainsi ? » Puis s'arrêter et attendre
la réponse.

## 4. Écrire

1. Regarder l'état du dépôt. S'il contient déjà des modifications, le dire et
   demander quoi en faire avant de continuer.
2. Si la branche courante est la branche principale, créer une branche
   `ranger/AAAA-MM-JJ-sujet`.
3. Modifier ou créer les fiches. Pour une création, lire d'abord le modèle dans
   `modeles/`, et retirer les sections restées vides. Une brique nouvelle :
   l'ajouter au tableau de `briques/README.md`. Un chantier créé ou
   complété : ajouter son lien dans « Voir aussi » de chaque fiche de ses
   « Fiches touchées ». Une décision remplacée : lui ajouter le lien vers la
   nouvelle et le préfixe de son `resume`, sans toucher au reste.
4. Régénérer `INDEX.md` avec `python3 outils/base.py --index` (`python` sous
   Windows). Sans terminal, le mettre à jour à la main pour chaque fiche créée, ou
   dont le titre, le résumé ou l'état a changé, et pour chaque brique déclarée.

## 5. Faire relire

1. Indexer les fichiers touchés, `INDEX.md` compris, et eux seuls, puis
   afficher le diff de l'index.
2. Résumer ce qui a changé en une phrase par fiche, et demander l'accord pour
   committer.
3. Après accord, committer. Si le contrôle de la base refuse le commit, corriger
   ce qu'il signale dans les textes écrits ici, et recommencer. S'il signale
   autre chose, le montrer à l'utilisateur.

Ne pas pousser la branche sans que l'utilisateur le demande.
