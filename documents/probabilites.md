# Probabilités et statistiques

## Espérance et variance
L'espérance est la moyenne des valeurs possibles, pondérées par leurs probabilités. Pour un dé équilibré, elle vaut 3,5. La variance mesure la dispersion autour de cette moyenne et l'écart type est sa racine carrée. L'espérance d'une somme est toujours la somme des espérances. Pour la variance, c'est vrai seulement si les variables sont non corrélées.

## Formule de Bayes
La formule de Bayes permet de retourner une probabilité conditionnelle : P(A|B) = P(B|A) P(A) / P(B). Exemple : une maladie touche une personne sur mille et le test se trompe dans 1 % des cas. Après un test positif, la probabilité d'être vraiment malade n'est que d'environ 9 %, car les faux positifs sont bien plus nombreux que les malades.

## Loi des grands nombres
Quand on répète une expérience un grand nombre de fois, la moyenne observée se rapproche de l'espérance. C'est ce qui justifie d'estimer une probabilité par une fréquence. La méthode de Monte-Carlo s'appuie dessus : on tire des points au hasard pour estimer une intégrale ou le nombre pi.

## Théorème central limite
La somme de nombreuses variables indépendantes de même loi suit à peu près une loi normale, quelle que soit la loi de départ, si la variance est finie. L'erreur sur une moyenne diminue comme 1 sur racine de n : pour être deux fois plus précis, il faut quatre fois plus de données. C'est la base des intervalles de confiance.

## Lois usuelles
La loi de Bernoulli décrit une expérience à deux issues. La loi binomiale compte les succès sur n essais indépendants. La loi de Poisson modélise le nombre d'événements rares sur une durée, comme les appels reçus en une heure. La loi exponentielle modélise le temps d'attente entre deux de ces événements, et elle est sans mémoire.

## Test statistique
Un test compare une hypothèse de départ, dite nulle, aux données observées. La p-valeur est la probabilité d'obtenir un résultat au moins aussi extrême si l'hypothèse nulle est vraie. Si elle passe sous un seuil fixé à l'avance, souvent 5 %, on rejette l'hypothèse. Une petite p-valeur ne dit pas que l'effet est grand, seulement qu'il est difficile à expliquer par le hasard.
