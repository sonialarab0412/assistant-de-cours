"""Lit les documents (.md, .txt, .pdf) et les coupe en passages."""

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Passage:
    source: str   # nom du fichier
    titre: str    # titre de la section, ou numéro de page pour un PDF
    texte: str


def lire(chemin):
    """Renvoie une liste de (titre, texte) pour un fichier."""
    if chemin.suffix == ".pdf":
        from pypdf import PdfReader  # importé ici : inutile si on n'a pas de PDF

        return [(f"page {i}", p.extract_text() or "") for i, p in enumerate(PdfReader(chemin).pages, 1)]
    contenu = chemin.read_text(encoding="utf-8")
    morceaux = re.split(r"^## +(.+)$", contenu, flags=re.M)
    if len(morceaux) == 1:
        return [("", contenu)]
    return list(zip(morceaux[1::2], morceaux[2::2]))


def couper(texte, taille=130, recouvrement=30):
    """Coupe un long texte en blocs de `taille` mots qui se chevauchent un peu."""
    mots = texte.split()
    if len(mots) <= taille:
        return [" ".join(mots)] if mots else []
    pas = taille - recouvrement
    return [" ".join(mots[i : i + taille]) for i in range(0, max(1, len(mots) - recouvrement), pas)]


def charger(dossier):
    passages = []
    for chemin in sorted(Path(dossier).iterdir()):
        if chemin.suffix in {".md", ".txt", ".pdf"}:
            for titre, texte in lire(chemin):
                passages += [Passage(chemin.name, titre, bloc) for bloc in couper(texte)]
    return passages
