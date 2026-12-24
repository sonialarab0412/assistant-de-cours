"""Mesure la qualité de la recherche sur des questions dont on connaît le bon passage."""

import json

from decoupage import charger
from recherche import Moteur

METHODES = {"bm25": "BM25", "lsa": "LSA", "fusion": "Fusion"}


def rangs(moteur, questions, methode):
    """Position du bon passage pour chaque question (1 = trouvé du premier coup)."""
    resultat = []
    for question in questions:
        classement = [moteur.passages[i] for i in moteur.classer(question["q"], methode)]
        bons = [r for r, p in enumerate(classement, 1) if (p.source, p.titre) == (question["source"], question["titre"])]
        resultat.append(bons[0])
    return resultat


def mesurer(liste):
    n = len(liste)
    return {
        "rappel@1": sum(r <= 1 for r in liste) / n,
        "rappel@3": sum(r <= 3 for r in liste) / n,
        "MRR": sum(1 / r for r in liste) / n,
    }


if __name__ == "__main__":
    questions = json.load(open("questions.json", encoding="utf-8"))
    moteur = Moteur(charger("documents"))
    print(f"{len(moteur.passages)} passages, {len(questions)} questions\n")
    print(f"{'Méthode':10} {'rappel@1':>9} {'rappel@3':>9} {'MRR':>6}")
    resultats = {}
    for cle, nom in METHODES.items():
        liste = rangs(moteur, questions, cle)
        resultats[cle] = mesurer(liste)
        print(f"{nom:10} {resultats[cle]['rappel@1']:9.0%} {resultats[cle]['rappel@3']:9.0%} {resultats[cle]['MRR']:6.2f}")
        ratees = [q["q"] for q, r in zip(questions, liste) if r > 3]
        if cle == "fusion" and ratees:
            print("\nQuestions ratées par la fusion :", *ratees, sep="\n  - ")
    json.dump(resultats, open("resultats.json", "w"), indent=2)
