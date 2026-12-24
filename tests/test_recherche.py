import json
import sys
from pathlib import Path

import numpy as np

RACINE = Path(__file__).parents[1]
sys.path.insert(0, str(RACINE))
from decoupage import charger, couper
from evaluer import mesurer, rangs
from recherche import BM25, Moteur, fusionner, mots
from reponse import par_extraits


def test_mots_enleve_accents_pluriels_et_mots_vides():
    assert mots("Les Réseaux et les processus") == mots("reseau processus")


def test_couper_ne_perd_aucun_mot():
    texte = " ".join(f"m{i}" for i in range(500))
    assert {m for bloc in couper(texte, 100, 20) for m in bloc.split()} == set(texte.split())


def test_bm25_prefere_le_mot_rare():
    # « le » est partout, « sémaphore » n'est que dans le deuxième texte.
    scores = BM25(["un verrou simple", "un sémaphore avec verrou", "un verrou"]).scores("sémaphore verrou")
    assert int(np.argmax(scores)) == 1


def test_fusion_garde_ce_qui_est_bien_place_partout():
    assert fusionner([[0, 1, 2], [1, 0, 2]])[2] == 2


def test_chaque_question_vise_un_passage_qui_existe():
    titres = {(p.source, p.titre) for p in charger(RACINE / "documents")}
    questions = json.loads((RACINE / "questions.json").read_text(encoding="utf-8"))
    assert all((q["source"], q["titre"]) in titres for q in questions)


def test_la_recherche_reste_bonne():
    """Si une modification fait baisser les résultats, ce test le voit."""
    questions = json.loads((RACINE / "questions.json").read_text(encoding="utf-8"))
    resultat = mesurer(rangs(Moteur(charger(RACINE / "documents")), questions, "fusion"))
    assert resultat["rappel@1"] >= 0.85 and resultat["rappel@3"] >= 0.95


def test_la_reponse_cite_ses_sources():
    passages = Moteur(charger(RACINE / "documents")).chercher("Que veut dire l'erreur 404 ?")
    reponse = par_extraits("Que veut dire l'erreur 404 ?", passages)
    assert "404" in reponse and "[1]" in reponse
