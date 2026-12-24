# Algorithmique

## Complexité
La complexité mesure comment le temps ou la mémoire augmentent avec la taille n des données. On garde l'ordre de grandeur et on oublie les constantes. Un algorithme en O(n) double son temps quand on double les données, un algorithme en O(n²) le quadruple. O(log n) grandit si lentement qu'un milliard d'éléments ne demande qu'une trentaine d'étapes.

## Recherche dichotomique
Pour chercher dans un tableau trié, on compare avec l'élément du milieu et on élimine la moitié qui ne peut pas contenir la valeur. On recommence sur la moitié restante. Chaque étape divise le problème par deux, donc la recherche est en O(log n). Si le tableau n'est pas trié, la méthode donne des résultats faux.

## Tri fusion
Le tri fusion coupe le tableau en deux, trie chaque moitié, puis fusionne les deux parties triées. Il fait toujours de l'ordre de n log n comparaisons, même dans le pire cas. Il est stable : deux éléments égaux gardent leur ordre de départ. Son défaut est de demander un tableau supplémentaire de même taille.

## Tri rapide
Le tri rapide choisit un pivot, place les plus petits à gauche et les plus grands à droite, puis recommence de chaque côté. En moyenne il est en O(n log n) et il trie sur place. Si le pivot est toujours mal choisi, il tombe à O(n²). Tirer le pivot au hasard rend ce mauvais cas très improbable.

## Parcours de graphes
Le parcours en largeur explore d'abord tous les voisins, avec une file. Il donne le plus court chemin en nombre d'arêtes. Le parcours en profondeur suit une branche jusqu'au bout avant de revenir en arrière, avec une pile ou la récursivité. Il sert à détecter les cycles et à ordonner des tâches. Les deux sont en O(sommets + arêtes).

## Algorithme de Dijkstra
Dijkstra calcule les plus courts chemins depuis un sommet quand les poids sont positifs. On garde une file de priorité, on choisit à chaque étape le sommet non traité le plus proche et on met à jour ses voisins. Avec un poids négatif, le résultat peut être faux : on utilise alors l'algorithme de Bellman-Ford.

## Programmation dynamique
La programmation dynamique résout un problème à partir de sous-problèmes qui se répètent, en gardant leurs résultats pour ne pas les recalculer. Le calcul naïf de Fibonacci est exponentiel, alors qu'il devient linéaire si on mémorise les valeurs. On retrouve la méthode dans le problème du sac à dos et dans la distance d'édition entre deux mots.
