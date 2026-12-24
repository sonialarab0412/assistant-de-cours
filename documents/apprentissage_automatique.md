# Apprentissage automatique

## Supervisé ou non supervisé
En apprentissage supervisé, chaque exemple est accompagné de la bonne réponse. On parle de classification quand on prédit une catégorie et de régression quand on prédit un nombre. En apprentissage non supervisé, il n'y a pas de réponse : l'algorithme cherche des groupes, comme les k-moyennes, ou résume les données, comme l'analyse en composantes principales.

## Surapprentissage
Un modèle surapprend quand il retient les détails et le bruit des données d'entraînement au lieu de la règle générale. Il est alors excellent sur ce qu'il a déjà vu et mauvais sur le reste. On le repère quand l'erreur de validation remonte alors que l'erreur d'entraînement continue de baisser. Remèdes : plus de données, un modèle plus simple, de la régularisation, ou un arrêt anticipé.

## Jeux d'entraînement, de validation et de test
On sépare les données en trois. L'entraînement sert à ajuster les paramètres, la validation à choisir les réglages, et le test à mesurer la qualité une seule fois, à la fin. Si on regarde le test pour faire des choix, la note finale est trop optimiste. Avec peu de données, la validation croisée fait tourner la partie mise de côté.

## Descente de gradient
La descente de gradient modifie les paramètres dans la direction qui fait baisser l'erreur le plus vite. Le taux d'apprentissage fixe la taille du pas : trop grand, l'erreur diverge ; trop petit, l'entraînement traîne. La version stochastique calcule le gradient sur un petit lot d'exemples, ce qui est plus rapide et aide à sortir des mauvais creux.

## Réseaux de neurones et rétropropagation
Un réseau de neurones enchaîne des combinaisons linéaires et des fonctions non linéaires comme ReLU. Sans ces fonctions, empiler les couches ne servirait à rien. La rétropropagation applique la règle de la chaîne, de la dernière couche vers la première, pour calculer le gradient de chaque poids en un seul passage arrière.

## Précision, rappel et F1
La précision est la part des alertes qui étaient justifiées. Le rappel est la part des vrais cas qu'on a réussi à trouver. Pour dépister une maladie, on préfère un rappel élevé, quitte à avoir de fausses alertes. Le score F1 est la moyenne harmonique des deux. Sur des classes déséquilibrées, l'exactitude seule est trompeuse.

## Génération augmentée par la recherche
Un modèle de langue peut inventer une réponse avec assurance. Avec le RAG, on cherche d'abord les passages utiles dans une base de documents, puis on les donne au modèle avec la question. Il répond à partir de ces textes et peut citer ses sources. La qualité dépend surtout de la recherche : si le bon passage n'est pas trouvé, la réponse sera mauvaise.
