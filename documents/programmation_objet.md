# Programmation objet

## Classe et objet
Une classe est un modèle qui décrit des attributs et des méthodes. Un objet est une instance de cette classe, créée avec `new` en Java. Le constructeur initialise les attributs. Un attribut déclaré `static` appartient à la classe et non à chaque objet : il n'en existe qu'un seul exemplaire, partagé par toutes les instances.

## Encapsulation
Encapsuler, c'est cacher les détails internes d'un objet et n'exposer que ce qui est utile. On déclare les attributs `private` et on passe par des méthodes publiques. L'objet peut alors vérifier les valeurs reçues, et on peut changer son fonctionnement interne sans casser le code qui l'utilise.

## Héritage et polymorphisme
Une classe fille hérite des attributs et des méthodes de sa classe mère, et peut en redéfinir certaines. Grâce au polymorphisme, une variable de type `Animal` peut contenir un `Chien`, et l'appel `parler()` exécute la version du chien. Le choix se fait à l'exécution, selon le type réel de l'objet : c'est la liaison dynamique.

## Interface et classe abstraite
Une interface déclare ce que l'on doit savoir faire, sans dire comment. Une classe peut implémenter plusieurs interfaces, alors qu'elle n'hérite que d'une seule classe en Java. Une classe abstraite ne peut pas être instanciée non plus, mais elle peut contenir des attributs et du code commun à ses classes filles.

## Exceptions
Une exception signale un problème et interrompt le déroulement normal. On la lance avec `throw` et on la traite dans un bloc `try` suivi de `catch`. Le bloc `finally` s'exécute dans tous les cas, par exemple pour fermer un fichier. En Java, les exceptions contrôlées doivent être attrapées ou déclarées avec `throws`.

## Généricité et collections
La généricité permet d'écrire `List<String>` au lieu d'une liste de n'importe quoi. Le compilateur vérifie les types et évite les conversions. Une `ArrayList` accède vite à un élément par son indice. Une `HashMap` associe une clé à une valeur et la retrouve en temps constant en moyenne, à condition de bien définir `equals` et `hashCode` ensemble.
