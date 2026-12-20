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
}
STATUTS = ("constaté", "décidé", "rapporté", "supposé")
RESUME_MAX = 160
LIGNES_MAX = 150
AGE_MAX_JOURS = 180

NOM = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*\.md")
NOM_DECISION = re.compile(r"\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md")
LIEN = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FAIT = re.compile(r"- \[(%s)\] \S" % "|".join(STATUTS))


def lire_entete(texte):
    """Les couples `cle: valeur` de l'en-tête, ou None s'il manque."""
    lignes = texte.splitlines()
    if not lignes or lignes[0] != "---" or "---" not in lignes[1:]:
        return None
    entete = {}
    for ligne in lignes[1 : lignes.index("---", 1)]:
        cle, deux_points, valeur = ligne.partition(":")
        if deux_points:
            entete[cle.strip()] = valeur.strip()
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


def faits(texte):
    """Les puces de premier niveau de la section « Faits », suites comprises."""
    puces, dans_section = [], False
    for ligne in texte.splitlines():
        if ligne.startswith("## "):
            dans_section = ligne[3:].strip() == "Faits"
        elif dans_section and ligne.startswith("- "):
            puces.append(ligne)
        elif dans_section and puces and ligne.strip():
            puces[-1] += "\n" + ligne
    return puces


def controler_liens(racine, fichier, texte):
    for cible in LIEN.findall(sans_code(texte)):
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", cible) or cible.startswith("#"):
            continue
        chemin = (fichier.parent / unquote(cible.split("#")[0])).resolve()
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
        elif not decision and (aujourdhui - date).days > AGE_MAX_JOURS:
            avertissements.append("non vérifiée depuis le %s" % valeur)

    for puce in faits(texte):
        debut = puce.splitlines()[0]
        if not FAIT.match(debut):
            erreurs.append("fait sans statut connu : %s" % debut)
        if not re.search(r"Source : (?!…)\S", puce):
            erreurs.append("fait sans source : %s" % debut)
    return erreurs, avertissements


def fiches(racine, dossier):
    return sorted((racine / dossier).rglob("*.md"))


def construire_index(racine):
    lignes = [
        "# Index",
        "",
        "Une ligne par fiche, recopiée de son en-tête. Termes du produit :",
        "[glossaire](glossaire.md).",
    ]
    for dossier, titre in DOSSIERS.items():
        lignes += ["", "## " + titre, ""]
        entrees = []
        for fichier in fiches(racine, dossier):
            entete = lire_entete(fichier.read_text(encoding="utf-8")) or {}
            entrees.append(
                "- [%s](%s) — %s"
                % (
                    entete.get("titre", fichier.stem),
                    fichier.relative_to(racine).as_posix(),
                    entete.get("resume", ""),
                )
            )
        lignes += entrees or ["Aucune fiche."]
    return "\n".join(lignes) + "\n"


def controler(racine, aujourdhui):
    """Rend (erreurs, avertissements), chacun préfixé du chemin concerné."""
    erreurs, avertissements, titres = [], [], {}
    for fichier in sorted(racine.rglob("*.md")):
        relatif = fichier.relative_to(racine)
        parties = relatif.parts
        if parties[0].startswith("."):
            continue
        texte = fichier.read_text(encoding="utf-8")
        trouvees = []
        if parties[0] != "modeles":
            trouvees += controler_liens(racine, fichier, texte)

        exemple = parties[0] == "exemples"
        dossier = parties[1] if exemple and len(parties) > 2 else parties[0]
        if dossier in DOSSIERS:
            e, a = controler_fiche(fichier, dossier, texte, aujourdhui)
            trouvees += e
            avertissements += ["%s : %s" % (relatif, m) for m in a]
            titre = (lire_entete(texte) or {}).get("titre", "").casefold()
            if titre and titre in titres:
                trouvees.append("même titre que %s" % titres[titre])
            titres.setdefault(titre, relatif)
        elif parties[0] == "a-trier":
            avertissements.append("%s : à ranger" % relatif)
        erreurs += ["%s : %s" % (relatif, m) for m in trouvees]

    index = racine / "INDEX.md"
    if not index.exists() or index.read_text(encoding="utf-8") != construire_index(racine):
        erreurs.append("INDEX.md : pas à jour, lancer python3 outils/base.py --index")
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
    total = sum(len(fiches(racine, d)) for d in DOSSIERS)
    print("%d fiche(s), %d erreur(s), %d avertissement(s)" % (total, len(erreurs), len(avertissements)))
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
