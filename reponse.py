"""Construit la réponse : avec un modèle de langue si une clé est fournie, sinon avec des extraits."""

import json
import os
import re
import urllib.request

from recherche import mots

CONSIGNE = (
    "Tu réponds à la question uniquement avec les passages fournis. "
    "Cite le numéro du passage entre crochets après chaque idée, par exemple [1]. "
    "Si la réponse n'est pas dans les passages, dis-le."
)


def avec_modele(question, passages):
    """Appelle n'importe quelle API compatible avec le format « chat/completions »."""
    contexte = "\n\n".join(f"[{i}] ({p.source}, {p.titre})\n{p.texte}" for i, p in enumerate(passages, 1))
    corps = {
        "model": os.environ["LLM_MODELE"],
        "temperature": 0,
        "messages": [
            {"role": "system", "content": CONSIGNE},
            {"role": "user", "content": f"Passages :\n{contexte}\n\nQuestion : {question}"},
        ],
    }
    requete = urllib.request.Request(
        os.environ["LLM_URL"].rstrip("/") + "/chat/completions",
        data=json.dumps(corps).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {os.environ.get('LLM_CLE', '')}"},
    )
    with urllib.request.urlopen(requete, timeout=60) as r:
        return json.load(r)["choices"][0]["message"]["content"].strip()


def par_extraits(question, passages, n=2):
    """Sans modèle : garde les phrases qui partagent le plus de mots avec la question."""
    cherches = set(mots(question))
    candidates = []
    for i, p in enumerate(passages, 1):
        for position, phrase in enumerate(re.split(r"(?<=[.!?])\s+", p.texte)):
            commun = len(cherches & set(mots(phrase)))
            candidates.append((commun - 0.3 * (i - 1), -i, -position, f"{phrase} [{i}]"))
    meilleures = sorted(candidates, reverse=True)[:n]
    return " ".join(c[-1] for c in sorted(meilleures, key=lambda c: (-c[1], -c[2])))


def repondre(question, passages):
    if os.environ.get("LLM_URL") and os.environ.get("LLM_MODELE"):
        return avec_modele(question, passages)
    return par_extraits(question, passages)
