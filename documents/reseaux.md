# Réseaux

## Modèle en couches
Une communication est découpée en couches, chacune utilisant les services de celle du dessous. Le modèle TCP/IP en compte quatre : accès au réseau, internet, transport et application. À l'envoi, chaque couche ajoute son en-tête : c'est l'encapsulation. À la réception, chaque couche retire le sien. On peut ainsi changer le Wi-Fi pour un câble sans toucher au navigateur.

## TCP
TCP ouvre une connexion en trois échanges : SYN, SYN-ACK, ACK. Il numérote les octets, attend des accusés de réception et renvoie ce qui s'est perdu. Les données arrivent donc complètes et dans l'ordre. TCP adapte aussi son débit : la fenêtre de réception protège le destinataire et le contrôle de congestion protège le réseau.

## UDP
UDP envoie des datagrammes sans établir de connexion. Rien ne garantit leur arrivée ni leur ordre, mais l'en-tête est minuscule et il n'y a aucune attente. On le choisit quand une donnée en retard ne sert plus à rien : appel vocal, jeu en ligne, diffusion vidéo en direct. Les requêtes DNS l'utilisent aussi car elles tiennent en un seul paquet.

## Adresses IP et sous-réseaux
Une adresse IPv4 tient sur 32 bits. Le masque sépare la partie réseau de la partie machine : dans 192.168.1.0/24, les 24 premiers bits désignent le réseau et il reste 254 adresses utilisables pour les machines. Deux machines du même sous-réseau se parlent directement. Sinon, elles passent par une passerelle, c'est-à-dire un routeur.

## Routage
Un routeur lit l'adresse de destination de chaque paquet et cherche dans sa table la route la plus précise, celle qui a le plus long préfixe commun. OSPF calcule les plus courts chemins à l'intérieur d'un réseau, avec l'algorithme de Dijkstra. BGP échange les routes entre opérateurs et tient compte de leurs accords, pas seulement de la distance.

## DNS
Le DNS traduit un nom de domaine en adresse IP. Le résolveur interroge d'abord un serveur racine, puis celui de l'extension, puis le serveur qui fait autorité sur le domaine. La réponse est gardée en cache pendant une durée fixée par le TTL. Un enregistrement A donne une adresse IPv4, un enregistrement MX indique le serveur de courrier.

## HTTP et HTTPS
HTTP est un protocole de requêtes et de réponses. GET demande une ressource, POST envoie des données. Le code 200 annonce un succès, 404 une page introuvable et 500 une erreur du serveur. HTTP ne garde aucun souvenir d'une requête à l'autre, d'où l'usage des cookies. HTTPS ajoute TLS, qui chiffre l'échange et vérifie l'identité du site avec un certificat.
