# Bases de données

## Modèle relationnel et clés
Les données sont rangées dans des tables faites de lignes et de colonnes. Une clé primaire identifie chaque ligne de façon unique. Une clé étrangère reprend la clé primaire d'une autre table et crée un lien entre les deux. Le système refuse alors d'enregistrer une commande dont le client n'existe pas : c'est l'intégrité référentielle.

## Jointures
Une jointure combine les lignes de deux tables selon une condition. Avec INNER JOIN, on ne garde que les lignes qui ont une correspondance des deux côtés. Avec LEFT JOIN, on garde toutes les lignes de la table de gauche et on complète par NULL quand il manque une correspondance. C'est utile pour lister aussi les clients qui n'ont rien commandé.

## Normalisation
Normaliser, c'est découper les tables pour ne pas répéter la même information. En première forme normale, chaque case contient une seule valeur. En deuxième, chaque colonne dépend de toute la clé. En troisième, une colonne ne dépend pas d'une autre colonne qui n'est pas une clé. On évite ainsi les anomalies de mise à jour, au prix de jointures plus nombreuses.

## Index
Un index évite de parcourir toute la table. Le plus courant est l'arbre B+, qui retrouve une valeur en quelques accès au disque et permet aussi les recherches par intervalle. Un index prend de la place et ralentit les écritures, car il faut le tenir à jour. On en crée donc surtout sur les colonnes souvent utilisées dans WHERE ou dans une jointure.

## Transactions ACID
Une transaction regroupe plusieurs opérations qui réussissent toutes ou échouent toutes. ACID résume quatre garanties : atomicité, cohérence, isolation, durabilité. Pendant un virement, on ne peut pas débiter un compte sans créditer l'autre. COMMIT valide la transaction et ROLLBACK l'annule. L'isolation évite que deux transactions simultanées se marchent dessus.

## Agrégation
GROUP BY rassemble les lignes qui ont la même valeur, puis une fonction comme COUNT, SUM ou AVG calcule un résultat par groupe. WHERE filtre les lignes avant le regroupement, HAVING filtre les groupes après. Pour garder les villes de plus de cent clients, il faut donc HAVING COUNT(*) > 100.
