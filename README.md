# Assistant de cours

Pose une question en français, l'assistant retrouve le bon passage dans tes fiches de cours et répond en citant ses sources. C'est le principe du RAG (génération augmentée par la recherche), avec un moteur de recherche écrit de zéro.

```text
$ python demander.py "Comment éviter un interblocage ?"
Il y a interblocage quand plusieurs processus s'attendent mutuellement et que plus personne n'avance. [1]
Pour l'éviter, il suffit d'en casser une. [1]

[1] systemes.md, Interblocage
[2] algorithmique.md, Programmation dynamique
[3] algorithmique.md, Tri fusion
```

## Est-ce que ça marche ?

51 questions, une par passage, dont on connaît la bonne réponse. Elles sont formulées autrement que le cours : « Comment un nom de site devient-il une adresse IP ? » doit retrouver le passage sur le DNS.

| Méthode | Bon passage en 1er | Dans les 3 premiers | MRR |
| --- | ---: | ---: | ---: |
| BM25 (mots en commun) | 86 % | 96 % | 0,91 |
| LSA (thèmes en commun) | 84 % | 96 % | 0,91 |
| **Fusion des deux** | **88 %** | **96 %** | **0,93** |

Les deux méthodes ne se trompent pas sur les mêmes questions, donc les combiner aide. `python evaluer.py` refait la mesure.

Deux questions échouent encore, par exemple « Pourquoi deux programmes peuvent rester bloqués à s'attendre ? » : le cours parle de *processus* et d'*interblocage*, et aucun mot n'est commun. Un modèle d'embeddings réglerait ce cas, c'est la prochaine étape.

## Comment ça marche

1. **Découper** : chaque section du cours devient un passage. Un texte long est coupé en blocs de 130 mots qui se chevauchent.
2. **Chercher** : BM25 compte les mots en commun en donnant plus de poids aux mots rares. LSA projette les textes sur 40 thèmes avec une SVD, et compare les directions.
3. **Fusionner** : un passage bien classé par les deux méthodes remonte (fusion par rang réciproque).
4. **Répondre** : si une clé d'API est fournie, un modèle de langue rédige à partir des passages, avec l'obligation de les citer. Sinon, l'assistant renvoie les phrases les plus proches de la question.

| Fichier | Rôle |
| --- | --- |
| `decoupage.py` | lecture des `.md`, `.txt` et `.pdf` |
| `recherche.py` | BM25, LSA et fusion, avec NumPy |
| `reponse.py` | réponse par modèle de langue ou par extraits |
| `evaluer.py`, `questions.json` | mesure de la qualité |
| `documents/` | 8 fiches de révision d'informatique et de maths |

## Lancer le projet

```bash
pip install -r requirements.txt
python demander.py "À quoi sert un index ?"
python -m pytest        # 7 tests
```

Avec tes propres cours : `python demander.py "ta question" --dossier chemin/vers/tes/cours`.

Avec un modèle de langue, n'importe quelle API au format « chat completions » convient, y compris un modèle local :

```bash
export LLM_URL=http://localhost:11434/v1 LLM_MODELE=nom-du-modele LLM_CLE=ta-cle
```

La clé reste dans une variable d'environnement, jamais dans le code.

## Limites

Le jeu de test est petit et ses questions ont été écrites en même temps que les fiches : sur de vrais cours, le score sera sans doute plus bas. Les tableaux et les schémas des PDF ne sont pas lus.
