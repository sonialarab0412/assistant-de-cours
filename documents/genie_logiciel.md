# Génie logiciel

## Gestion de versions avec Git
Git garde l'historique d'un projet sous forme de commits. Une branche permet de travailler sur une nouveauté sans toucher à la version principale. On la fusionne ensuite avec `merge`. Un conflit apparaît quand deux branches ont modifié les mêmes lignes : il faut alors choisir à la main ce que l'on garde. `git revert` annule un commit sans effacer l'historique.

## Tests
Un test unitaire vérifie une petite partie du code, isolée du reste. Un test d'intégration vérifie que plusieurs parties fonctionnent ensemble. Un test de non-régression empêche un bug corrigé de revenir. La couverture mesure la part du code exécutée par les tests, mais une couverture de 100 % ne prouve pas que le programme est juste.

## Intégration continue
À chaque envoi de code, un serveur construit le projet et lance tous les tests automatiquement. On découvre ainsi une erreur quelques minutes après l'avoir introduite, quand elle est encore facile à trouver. Le déploiement continu va plus loin et met en ligne chaque version qui passe les tests.

## Patrons de conception
Un patron de conception est une solution connue à un problème fréquent. Le patron Observateur prévient automatiquement des objets quand un autre change. Le patron Stratégie permet de changer d'algorithme sans modifier le code qui l'appelle. Le Singleton garantit une seule instance, mais il complique les tests car il crée un état global.

## Méthodes agiles
Une équipe agile livre souvent de petites versions et s'adapte aux retours. En Scrum, le travail est découpé en sprints de une à quatre semaines, avec une courte réunion chaque jour et une rétrospective à la fin. Le cycle en V fait l'inverse : tout est spécifié au début, ce qui convient quand les besoins ne bougent pas.

## Diagrammes UML
UML décrit un logiciel avec des schémas. Le diagramme de cas d'utilisation montre ce que chaque acteur peut faire. Le diagramme de classes montre les classes, leurs attributs et leurs liens. Le diagramme de séquence montre, dans le temps, les messages échangés entre les objets pendant un scénario.
