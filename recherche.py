"""Trois façons de retrouver les bons passages : BM25, LSA et la fusion des deux."""

import math
import re
import unicodedata
from collections import Counter

import numpy as np

MOTS_VIDES = set(
    "a au aux avec c ce ces cet cette comment d dans de des du elle en est et eu il ils j je l la le les leur "
    "lui m ma mais me mes mon n ne nos nous on ont ou par pas peut plus pour pourquoi qu quand que quel quelle "
    "quelles quels qui quoi s sa se ses si son sont sur t ta te tes ton tu un une vos vous y faire fait sert".split()
)


def mots(texte):
    """Minuscules, sans accents, sans mots vides, et sans marque de pluriel."""
    texte = unicodedata.normalize("NFD", texte.lower())
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    resultat = []
    for mot in re.findall(r"[a-z0-9]+", texte):
        if mot in MOTS_VIDES:
            continue
        resultat.append(re.sub(r"(es|s|x|e)$", "", mot) if len(mot) > 3 else mot)
    return resultat


class BM25:
    """Score par mots en commun : un mot rare compte plus, un long passage ne doit pas être avantagé."""

    def __init__(self, textes, k1=1.5, b=0.75):
        self.docs = [Counter(mots(t)) for t in textes]
        self.longueurs = [sum(d.values()) for d in self.docs]
        self.moyenne = sum(self.longueurs) / len(self.docs)
        presence = Counter(m for d in self.docs for m in d)
        n = len(self.docs)
        self.idf = {m: math.log(1 + (n - df + 0.5) / (df + 0.5)) for m, df in presence.items()}
        self.k1, self.b = k1, b

    def scores(self, question):
        resultat = np.zeros(len(self.docs))
        for i, (doc, longueur) in enumerate(zip(self.docs, self.longueurs)):
            norme = self.k1 * (1 - self.b + self.b * longueur / self.moyenne)
            for m in mots(question):
                if m in doc:
                    resultat[i] += self.idf[m] * doc[m] * (self.k1 + 1) / (doc[m] + norme)
        return resultat


class LSA:
    """Analyse sémantique latente : TF-IDF puis SVD, pour comparer des thèmes et pas seulement des mots."""

    def __init__(self, textes, dimensions=40):
        self.vocabulaire = {}
        for t in textes:
            for terme in self.termes(t):
                self.vocabulaire.setdefault(terme, len(self.vocabulaire))
        comptes = np.array([self.compter(t) for t in textes])
        self.idf = np.log((1 + len(textes)) / (1 + (comptes > 0).sum(axis=0))) + 1
        matrice = self.ponderer(comptes)
        _, _, Vt = np.linalg.svd(matrice, full_matrices=False)
        self.axes = Vt[:dimensions].T
        self.vecteurs = self.normaliser(matrice @ self.axes)

    @staticmethod
    def termes(texte):
        """Mots entiers et morceaux de 4 lettres : « ordonnanceur » ressemble ainsi à « ordonnancement »."""
        for mot in mots(texte):
            yield mot
            for i in range(len(mot) - 3):
                yield "#" + mot[i : i + 4]

    def compter(self, texte):
        v = np.zeros(len(self.vocabulaire))
        for terme in self.termes(texte):
            if terme in self.vocabulaire:
                v[self.vocabulaire[terme]] += 1
        return v

    def ponderer(self, comptes):
        return self.normaliser(np.log1p(comptes) * self.idf)

    @staticmethod
    def normaliser(M):
        return M / (np.linalg.norm(M, axis=-1, keepdims=True) + 1e-12)

    def scores(self, question):
        vecteur = self.normaliser(self.ponderer(self.compter(question)) @ self.axes)
        return self.vecteurs @ vecteur


def fusionner(classements, k=20):
    """Fusion par rang réciproque : un passage bien placé dans les deux listes remonte."""
    total = Counter()
    for classement in classements:
        for rang, i in enumerate(classement):
            total[i] += 1 / (k + rang + 1)
    return [i for i, _ in total.most_common()]


class Moteur:
    def __init__(self, passages):
        self.passages = passages
        textes = [f"{p.titre} {p.texte}" for p in passages]
        self.bm25, self.lsa = BM25(textes), LSA(textes)

    def classer(self, question, methode="fusion"):
        """Numéros des passages, du plus utile au moins utile."""
        listes = {
            "bm25": lambda: list(np.argsort(-self.bm25.scores(question), kind="stable")),
            "lsa": lambda: list(np.argsort(-self.lsa.scores(question), kind="stable")),
        }
        if methode == "fusion":
            return fusionner([listes["bm25"](), listes["lsa"]()])
        return listes[methode]()

    def chercher(self, question, n=3, methode="fusion"):
        return [self.passages[i] for i in self.classer(question, methode)[:n]]
