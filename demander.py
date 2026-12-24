"""Pose une question à tes cours : python demander.py "Pourquoi TCP est plus fiable qu'UDP ?" """

import argparse

from decoupage import charger
from recherche import Moteur
from reponse import repondre

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("question")
    a.add_argument("--dossier", default="documents")
    a.add_argument("--methode", choices=["bm25", "lsa", "fusion"], default="fusion")
    a.add_argument("-n", type=int, default=3, help="nombre de passages donnés au modèle")
    args = a.parse_args()
    passages = Moteur(charger(args.dossier)).chercher(args.question, args.n, args.methode)
    print(repondre(args.question, passages), "\n")
    for i, p in enumerate(passages, 1):
        print(f"[{i}] {p.source}, {p.titre}")
