#!/usr/bin/env python3
"""Contrôle la base de connaissances, et génère INDEX.md avec --index.

Les règles contrôlées sont décrites dans AGENTS.md. Sortie 0 si tout est bon,
1 si une erreur est trouvée. Les avertissements ne bloquent pas.
Python 3.9 ou plus, sans dépendance.
"""

import argparse
import datetime as dt
import re
import sys
from pathlib import Path
from urllib.parse import unquote

DOSSIERS = {
    "actes": "Actes",
    "composants": "Composants",
    "flux": "Flux",
    "exploitation": "Exploitation",
    "organisation": "Organisation",
    "decisions": "Décisions",
    "chantiers": "Chantiers",
}
STATUTS = ("constaté", "décidé", "rapporté", "supposé")
# État d'un chantier, et délai en jours au-delà duquel il faut le revérifier
# (None : chantier clos, qui ne se périme plus).
ETATS = {
    "envisagé": 90,
    "en spécification": 30,
    "en développement": 60,
    "livré": None,
    "abandonné": None,
}
RESUME_MAX = 160
LIGNES_MAX = 150
AGE_MAX_JOURS = 180

NOM = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*\.md")
NOM_DECISION = re.compile(r"\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md")
LIEN = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
PUCE = re.compile(r"(?:[-*+]|\d+[.)]) ")
SOUS_PUCE = re.compile(r"\s+(?:[-*+]|\d+[.)]) ")
FAIT = re.compile(r"\s*(?:[-*+]|\d+[.)]) \[(%s)\] \S" % "|".join(STATUTS))
# L'espace avant le deux-points peut manquer, ou être insécable.
SOURCE = re.compile(r"Source[^\S\n]*:[^\S\n]*(?!…)\S")
TITRES_CONTROLES = {"fait": "Faits", "faits": "Faits", "à trancher": "À trancher", "a trancher": "À trancher"}
# Les .md admis à la racine ; tout autre serait absent de l'index sans qu'on le voie.
FICHIERS_RACINE = ("AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "INDEX.md", "README.md", "glossaire.md")
DOSSIERS_HORS_FICHES = ("a-trier", "modeles", "outils", "skills")
BRIQUE = re.compile(r"\| *`([^`]+)` *\|([^|]*)\|")


def sans_guillemets(valeur):
    """La valeur sans les guillemets YAML qui l'entourent, s'il y en a."""
    if len(valeur) >= 2 and valeur[0] == valeur[-1] and valeur[0] in "\"'":
        guillemet, interieur = valeur[0], valeur[1:-1]
        return interieur.replace("''", "'") if guillemet == "'" else interieur.replace('\\"', '"')
    return valeur


def lire_entete(texte):
    """Les couples `cle: valeur` de l'en-tête, ou None s'il manque."""
    lignes = texte.splitlines()
    if not lignes or lignes[0] != "---" or "---" not in lignes[1:]:
        return None
    entete = {}
    for ligne in lignes[1 : lignes.index("---", 1)]:
        cle, deux_points, valeur = ligne.partition(":")
        if deux_points:
            entete[cle.strip()] = sans_guillemets(valeur.strip())
    return entete


def sans_code(texte):
    """Le texte sans ses blocs de code ni son code en ligne."""
    gardees, dans_bloc = [], False
    for ligne in texte.splitlines():
        if ligne.lstrip().startswith("```"):
            dans_bloc = not dans_bloc
        elif not dans_bloc:
            gardees.append(re.sub(r"`[^`]*`", "", ligne))
    return "\n".join(gardees)


def section(texte, titre):
    """Le texte de la section « titre » (niveau 2), sans son titre."""
    gardees, dedans = [], False
    for ligne in texte.splitlines():
        if ligne.startswith("## "):
            dedans = ligne[3:].strip() == titre
        elif dedans:
            gardees.append(ligne)
    return "\n".join(gardees)


def decouper(texte, debut):
    """Les puces du texte dont la première ligne suit `debut`, suites comprises."""
    puces = []
    for ligne in texte.splitlines():
        if debut.match(ligne):
            puces.append(ligne)
        elif puces and ligne.strip():
            puces[-1] += "\n" + ligne
    return puces


def controler_fait(puce, nom):
    """Un fait, ou une version « À trancher » : statut connu et source."""
    debut = puce.splitlines()[0].strip()
    if not FAIT.match(puce):
        yield "%s sans statut connu : %s" % (nom, debut)
    if not SOURCE.search(puce):
        yield "%s sans source (« Source : … ») : %s" % (nom, debut)


def controler_faits(texte):
    """Les sections « Faits » et « À trancher »."""
    for ligne in texte.splitlines():
        titre = re.match(r"#+\s+(.*?)\s*$", ligne)
        attendu = TITRES_CONTROLES.get(titre.group(1).casefold()) if titre else None
        if attendu and ligne.rstrip() != "## " + attendu:
            yield "titre « %s » : écrire « ## %s »" % (ligne.strip(), attendu)
    for puce in decouper(section(texte, "Faits"), PUCE):
        yield from controler_fait(puce, "fait")
    a_trancher = section(texte, "À trancher")
    points = decouper(a_trancher, PUCE)
    if a_trancher.strip() and not points:
        yield "« À trancher » sans puce : une par point, une sous-puce par version"
    for point in points:
        versions = decouper(point, SOUS_PUCE)
        if len(versions) < 2:
            yield "point à trancher sans deux versions : %s" % point.splitlines()[0]
        for version in versions:
            yield from controler_fait(version, "version à trancher")


def cibles(fichier, texte):
    """Les chemins absolus visés par les liens internes du texte."""
    for cible in LIEN.findall(sans_code(texte)):
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", cible) or cible.startswith("#"):
            continue
        yield cible, (fichier.parent / unquote(cible.split("#")[0])).resolve()


def controler_liens(racine, fichier, texte):
    for cible, chemin in cibles(fichier, texte):
        if not chemin.exists():
            yield "lien mort : %s" % cible
        elif racine not in chemin.parents and chemin != racine:
            yield "lien hors de la base : %s" % cible


def controler_fiche(fichier, dossier, texte, aujourdhui):
    """Rend (erreurs, avertissements) pour une fiche."""
    erreurs, avertissements = [], []
    decision = dossier == "decisions"
    if not (NOM_DECISION if decision else NOM).fullmatch(fichier.name):
        erreurs.append("nom de fichier non conforme")
    if len(texte.splitlines()) > LIGNES_MAX:
        erreurs.append("plus de %d lignes : découper par sujet" % LIGNES_MAX)

    entete = lire_entete(texte)
    if entete is None:
        erreurs.append("en-tête absent ou non fermé")
        return erreurs, avertissements
    for cle in ("titre", "resume"):
        if not entete.get(cle):
            erreurs.append("en-tête : %s manquant" % cle)
    if len(entete.get("resume", "")) > RESUME_MAX:
        erreurs.append("en-tête : resume de plus de %d caractères" % RESUME_MAX)

    age_max = AGE_MAX_JOURS
    if dossier == "chantiers":
        etat = entete.get("etat", "")
        if etat not in ETATS:
            erreurs.append("en-tête : etat doit valoir %s" % ", ".join(ETATS))
        else:
            age_max = ETATS[etat]
            if age_max is None and not section(texte, "Clôture").strip():
                erreurs.append("chantier %s sans section « Clôture »" % etat)

    cle_date = "decide_le" if decision else "verifie_le"
    valeur = entete.get(cle_date, "")
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", valeur):
            raise ValueError
        date = dt.date.fromisoformat(valeur)
    except ValueError:
        erreurs.append("en-tête : %s doit être une date AAAA-MM-JJ" % cle_date)
    else:
        if date > aujourdhui:
            erreurs.append("en-tête : %s est dans le futur" % cle_date)
        elif not decision and age_max is not None and (aujourdhui - date).days > age_max:
            avertissements.append("non vérifiée depuis le %s" % valeur)

    erreurs += controler_faits(texte)
    if not decision and not section(texte, "Faits").strip() and not section(texte, "À trancher").strip():
        avertissements.append("aucun fait : ni statut ni source à contrôler")
    return erreurs, avertissements


def controler_renvois(fichier, texte):
    """Un chantier ouvert : chaque fiche touchée doit renvoyer vers lui."""
    for cible, chemin in cibles(fichier, section(texte, "Fiches touchées")):
        if chemin.is_file() and chemin != fichier:
            retour = chemin.read_text(encoding="utf-8")
            if fichier not in (c for _, c in cibles(chemin, retour)):
                yield "fiche touchée sans renvoi vers ce chantier : %s" % cible


def briques_declarees(base):
    """Les briques du tableau de base/briques/README.md : {nom: rôle}, dans l'ordre."""
    readme = base / "briques" / "README.md"
    if not readme.exists():
        return {}
    return {
        m.group(1): m.group(2).strip()
        for m in map(BRIQUE.match, readme.read_text(encoding="utf-8").splitlines())
        if m
    }


def briques(base):
    """Les briques déclarées, puis celles qui ont un dossier sans être déclarées."""
    noms = list(briques_declarees(base))
    dossier = base / "briques"
    if dossier.is_dir():
        noms += sorted(d.name for d in dossier.iterdir() if d.is_dir() and d.name not in noms)
    return noms


def situer(relatif):
    """Rend (base, brique, dossier, problème) pour un chemin relatif à la racine.

    base vaut "" ou "exemples" ; brique vaut None hors de briques/ ; dossier est
    le premier dossier sous la base ou la brique, ou None pour un fichier posé
    directement à la racine de la base.
    """
    parties = relatif.parts
    base = ""
    if parties[0] == "exemples":
        base, parties = "exemples", parties[1:]
    if parties[0] != "briques":
        if len(parties) == 1:
            connu = parties[0] in (("README.md",) if base else FICHIERS_RACINE)
            return base, None, None, None if connu else "fichier hors d'un dossier de fiches"
        connu = parties[0] in DOSSIERS or (not base and parties[0] in DOSSIERS_HORS_FICHES)
        return base, None, parties[0], None if connu else "dossier inconnu : %s" % parties[0]
    if len(parties) == 2:
        probleme = None if parties[1] == "README.md" else "fichier hors d'une brique"
        return base, None, None, probleme
    if len(parties) == 3:
        return base, parties[1], None, "fichier hors d'un dossier de fiches"
    if parties[2] not in DOSSIERS:
        return base, parties[1], None, "dossier inconnu dans une brique : %s" % parties[2]
    return base, parties[1], parties[2], None


def fiches(racine, dossier):
    return sorted((racine / dossier).rglob("*.md"))


def ligne_index(racine, fichier, dossier):
    entete = lire_entete(fichier.read_text(encoding="utf-8")) or {}
    resume = entete.get("resume", "")
    if dossier == "chantiers":
        resume = "(%s) %s" % (entete.get("etat", "état inconnu"), resume)
    return "- [%s](%s) — %s" % (
        entete.get("titre", fichier.stem),
        fichier.relative_to(racine).as_posix(),
        resume,
    )


def construire_index(racine):
    lignes = [
        "# Index",
        "",
        "Une ligne par fiche, recopiée de son en-tête. Termes du produit :",
        "[glossaire](glossaire.md). Briques du produit :",
        "[briques/README.md](briques/README.md).",
        "",
        "## Transverse",
    ]
    for dossier, titre in DOSSIERS.items():
        lignes += ["", "### " + titre, ""]
        lignes += [ligne_index(racine, f, dossier) for f in fiches(racine, dossier)] or ["Aucune fiche."]

    roles = briques_declarees(racine)
    for brique in briques(racine):
        lignes += ["", "## Brique " + brique]
        if roles.get(brique):
            lignes += ["", roles[brique]]
        vide = True
        for dossier, titre in DOSSIERS.items():
            trouvees = fiches(racine, Path("briques", brique, dossier))
            if trouvees:
                vide = False
                lignes += ["", "### " + titre, ""]
                lignes += [ligne_index(racine, f, dossier) for f in trouvees]
        if vide:
            lignes += ["", "Aucune fiche."]
    return "\n".join(lignes) + "\n"


def controler(racine, aujourdhui):
    """Rend (erreurs, avertissements), chacun préfixé du chemin concerné."""
    erreurs, avertissements, titres = [], [], {}
    declarees = {b: briques_declarees(racine / b) for b in ("", "exemples")}
    for fichier in sorted(racine.rglob("*.md")):
        relatif = fichier.relative_to(racine)
        parties = relatif.parts
        if parties[0].startswith("."):
            continue
        texte = fichier.read_text(encoding="utf-8")
        trouvees = []
        if parties[0] != "modeles":
            trouvees += controler_liens(racine, fichier, texte)

        base, brique, dossier, probleme = situer(relatif)
        if probleme:
            trouvees.append(probleme)
        if brique is not None and brique not in declarees[base]:
            trouvees.append(
                "brique non déclarée dans %s : %s"
                % (Path(base, "briques", "README.md").as_posix(), brique)
            )
        if dossier in DOSSIERS:
            e, a = controler_fiche(fichier, dossier, texte, aujourdhui)
            trouvees += e
            entete = lire_entete(texte) or {}
            if dossier == "chantiers" and ETATS.get(entete.get("etat"), 0) is not None:
                trouvees += controler_renvois(fichier, texte)
            if base != "exemples":  # fictifs : rien à y revérifier
                avertissements += ["%s : %s" % (relatif, m) for m in a]
            titre = (lire_entete(texte) or {}).get("titre", "").casefold()
            if titre and titre in titres:
                trouvees.append("même titre que %s" % titres[titre])
            titres.setdefault(titre, relatif)
        elif dossier == "a-trier" and base == "" and brique is None:
            avertissements.append("%s : à ranger" % relatif)
        erreurs += ["%s : %s" % (relatif, m) for m in trouvees]

    index = racine / "INDEX.md"
    if not index.exists() or index.read_text(encoding="utf-8") != construire_index(racine):
        erreurs.append("INDEX.md : pas à jour, lancer python3 outils/base.py --index, puis git add INDEX.md")
    return erreurs, avertissements


def main():
    for flux in (sys.stdout, sys.stderr):
        flux.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Contrôle la base de connaissances.")
    parser.add_argument("--index", action="store_true", help="régénère INDEX.md avant le contrôle")
    parser.add_argument(
        "--racine", type=Path, default=Path(__file__).resolve().parent.parent,
        help="dossier de la base (défaut : celle du script)",
    )
    options = parser.parse_args()
    racine = options.racine.resolve()
    if options.index:
        (racine / "INDEX.md").write_text(construire_index(racine), encoding="utf-8")

    erreurs, avertissements = controler(racine, dt.date.today())
    for message in avertissements:
        print("avertissement  " + message)
    for message in erreurs:
        print("ERREUR  " + message, file=sys.stderr)
    total = sum(len(fiches(racine, d)) for d in DOSSIERS) + sum(
        len(fiches(racine, Path("briques", b, d))) for b in briques(racine) for d in DOSSIERS
    )
    print("%d fiche(s), %d erreur(s), %d avertissement(s)" % (total, len(erreurs), len(avertissements)))
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
