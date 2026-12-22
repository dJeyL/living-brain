# living-brain

La mémoire de l'équipe sur notre produit : des fiches Markdown courtes, une par
sujet, que chacun peut lire, interroger avec son agent et compléter.

## Trouver une réponse

Parcourir [INDEX.md](INDEX.md), ou ouvrir ce dépôt dans son éditeur et poser la
question à l'agent : [AGENTS.md](AGENTS.md) lui indique comment chercher et
comment citer ses sources.

Les fiches propres à une brique du produit sont dans
[briques/](briques/README.md), le transverse à la racine. Ce qui est prévu mais
pas encore livré est dans `chantiers/`, jamais mêlé à l'existant.

Pour interroger la base depuis un autre dépôt, la cloner à côté, l'ajouter au
workspace VSCode, puis copier
[modeles/instructions-autre-depot.md](modeles/instructions-autre-depot.md) dans
les instructions d'agent de ce dépôt.

## Compléter la base

- **Réponse introuvable, et tu l'as obtenue autrement** : ajoute-la dans la
  fiche concernée et ouvre une merge request.
- **Réponse introuvable, et tu ne l'as pas** : ouvre une issue avec la question
  telle que tu te l'es posée. La merge request qui apporte la réponse la ferme.
- **Réponse fausse ou périmée** : même chemin, en priorité. Un trou se voit, une
  erreur non.

Les modèles de fiches sont dans [modeles/](modeles/), des fiches fictives
remplies dans [exemples/](exemples/). Jamais de secret ni de donnée client ; un
nom de personne seulement pour un référent de son domaine, dans `organisation/`.

## Installer (une fois par clone)

Python 3.9 ou plus, sans dépendance. Sous Windows, la commande est souvent
`python` au lieu de `python3` ; le hook essaie les deux.

```bash
git config core.hooksPath .githooks
```

Chaque commit passe alors par le contrôle, qui porte sur ce qui est committé. On
peut aussi le lancer à la main, sur les fichiers du disque :

```bash
python3 outils/base.py            # contrôle la base, n'écrit rien
python3 outils/base.py --index    # régénère INDEX.md, puis contrôle
```

En cas de conflit Git sur `INDEX.md`, ne pas le résoudre à la main : lancer la
seconde commande.

## Utiliser avec MIAOU

1. Déclarer le clone de ce dépôt comme racine du serveur `local`, avec un
   plafond qui permet l'écriture.
2. Créer un Espace dédié, avec ce texte en description (chemin à adapter) :

   > La base de connaissances de l'équipe est dans `/chemin/vers/living-brain`.
   > Avant de répondre à une question sur le produit, lis son `AGENTS.md` et
   > applique-le. Les connaissances sur le produit sont tenues dans cette base,
   > pas dans la mémoire de MIAOU.

   La dernière phrase évite que MIAOU garde de son côté des souvenirs sur le
   produit, qui doubleraient la base et finiraient par la contredire.

3. Glisser [skills/ranger/SKILL.md](skills/ranger/SKILL.md) sur le panneau
   Skills, remplacer le chemin de la base dans le champ Contenu, enregistrer. Ne
   pas modifier le fichier du dépôt : ce chemin est propre à chaque poste.
4. Discuter normalement, d'un seul sujet par conversation. Envoyer `/ranger` dès
   que le sujet est épuisé : plus le tableau proposé est court, mieux on voit ce
   qui manque.
5. Pour une page de documentation, en coller le texte avec son titre et sa date
   dans une conversation neuve, une page à la fois, puis envoyer `/ranger`.

Dans tous les cas, chercher dans le tableau ce qui **manque** avant de répondre
« oui » : le relecteur de la merge request ne pourra pas le voir.

## Avant d'ouvrir la base à l'équipe

Déclarer les briques du produit dans [briques/README.md](briques/README.md).

Supprimer `exemples/` et sa mention ci-dessus dès que de vraies fiches peuvent
servir de référence : un agent qui cherche par mots-clés peut tomber dessus.
