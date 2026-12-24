# Systèmes d'exploitation

## Processus et threads
Un processus est un programme en cours d'exécution. Il possède son propre espace mémoire, ses fichiers ouverts et au moins un fil d'exécution. Les threads d'un même processus partagent la mémoire et les fichiers, mais chacun a sa pile et ses registres. Créer un thread coûte donc moins cher que créer un processus. En contrepartie, une erreur dans un thread peut faire tomber tout le processus.

## Ordonnancement
L'ordonnanceur choisit quel processus utilise le processeur. Avec le tourniquet, chaque processus reçoit un petit quantum de temps, puis passe son tour. Avec une politique par priorité, le plus prioritaire passe d'abord, au risque d'une famine pour les autres. Passer d'un processus à l'autre demande un changement de contexte : on sauvegarde les registres de l'un et on restaure ceux de l'autre.

## Mémoire virtuelle et pagination
Chaque processus voit une grande mémoire continue qui n'existe pas vraiment : c'est la mémoire virtuelle. Elle est découpée en pages, et la table des pages indique où chaque page se trouve en mémoire physique. Si la page demandée n'est pas chargée, un défaut de page se produit et le système va la lire sur le disque. Le TLB est un petit cache qui accélère la traduction des adresses.

## Section critique et exclusion mutuelle
Une section critique est une partie du code qui modifie une donnée partagée. Si deux threads l'exécutent en même temps, le résultat dépend de l'ordre d'exécution : c'est une condition de concurrence. Un verrou, ou mutex, garantit qu'un seul thread entre à la fois. Un sémaphore généralise l'idée avec un compteur, pour laisser entrer un nombre limité de threads.

## Interblocage
Il y a interblocage quand plusieurs processus s'attendent mutuellement et que plus personne n'avance. Quatre conditions doivent être réunies : exclusion mutuelle, détention et attente, pas de réquisition, attente circulaire. Pour l'éviter, il suffit d'en casser une. La méthode la plus courante consiste à toujours prendre les verrous dans le même ordre.

## Appels système
Un programme ordinaire tourne en mode utilisateur et n'a pas le droit de toucher directement au matériel. Pour lire un fichier ou envoyer un paquet, il fait un appel système. Le processeur passe alors en mode noyau, le système vérifie les droits, exécute la demande, puis rend la main. Sous Unix, `fork` crée une copie du processus et `exec` remplace son programme.
