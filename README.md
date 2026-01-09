Kyllian BUFFAUT 22011660    L3 INGE
Vivien BRIOUL 22302720      L3 INGE
Corentin FELLOUH 22303698   L3 INGE
Zakaria DIAZ                L3 INGE

commandes Django :

django-admin startproject cc2
cd cc2
python manage.py startapp observo
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 0.0.0.0:8000

Question 1 :
attributs : 

Modèle Observation :
- `date` : `DateTimeField` pour stocker la date et l'heure précises.
- `latitude` : `DecimalField` (max_digits=9, decimal_places=6) Suffisant assez bonne precision GPS.
- `longitude` : `DecimalField` (max_digits=9, decimal_places=6)
- `animal` : `ForeignKey` vers le modèle `Animal` (relation 1..*, un animal peut être observé plusieurs fois)
- `description` : `TextField`

Question 4 :
python manage.py makemigrations
python manage.py migrate
puis insertion a la main d'un animal pour tester depuis la page /admin
et insertion depuis le shell
python manage.py flush (pour ne pas polluer le commit)

Dans le modele Animal :
Le champ sous_ordre a été défini avec blank=True, null=True car dans la classification MSW, 
certains ordres ne sont pas divisés en sous-ordres. 
Il faut donc mettre ce champ en facultatif pour pas bloquer l'insertion

Question 20 : 
Pour cette question j'ai rajouté une fixture pour créer un admin par défautpour que la fixture observation fonctionne toujours (auteur = admin) :
**Login :** admin
**Mot de passe :** admin

Bien que le sujet stipule qu'un utilisateur ne doit voir que ses propres observations, nous avons fait le choix de conception d'autoriser les **Administrateurs** à visualiser l'ensemble des observations de la base de données dans la liste, afin de leur permettre d'assurer un rôle de modération.


# Extension :

  

## Fonctionalité 1 : Système de Filtrage des Observations

### Description

Cette extension ajoute un système complet de filtrage et de tri pour la liste des observations, permettant aux utilisateurs de rechercher et d'organiser efficacement les données enregistrées.

### Filtres disponibles

  ***Filtre par Animal :***

Liste déroulante affichant tous les animaux de la base de données qui permet de n'afficher que les observations d'une espèce spécifique

  
***Filtre par Auteur (Admins uniquement) :***

Liste déroulante des utilisateurs ayant créé au moins une observation permet aux administrateurs de consulter les observations d'un utilisateur spécifique.

Non visible pour les utilisateurs standard qui ne voient que leurs propres observations

***Tri par Date :***

  
Plus récent : affiche les observations les plus récentes en premier (par défaut)

Plus ancien : affiche les observations les plus anciennes en premier


***Filtre par Période :***

7 derniers jours

30 derniers jours

3 derniers mois

6 derniers mois

Dernière année

2 dernières années

Toutes (option par défaut)


## Fonctionalité 2 : Ajout des medias pour les animaux

 ## Description :
  
    Pour cette extension, nous avons choisi d'ajouter des medias (photos et audio) pour chaque animal.
    Ces medias sont stockés sur Wikimedia Commons et sont récupérés via l'API de Wikimedia Commons.
    Pour la methode, on as choisi de utiliser les vues asynchrone proposè par django pour recuperer les medias
    sans bloquer le chargement de la page. 

  ## Processus de récupération des medias :

    1. Lorsque l'utilisateur clique sur le bouton "Voir les medias", une requête est envoyée à l'API de Wikimedia Commons.
    2. L'API renvoie une liste des medias disponibles pour l'animal.
    3. Les medias sont affichés dans une fenetre modale.

    Le tout est géré par les vues asynchron.

## Fonctionalité 3 : Ajout d'une barre de recherche et d'un filtre pour la liste d'animaux

 ## Description :
  
    Cette extension ajoute un système de recherche et de filtrage pour la liste d'animaux, permettant aux utilisateurs de rechercher efficacement les animaux voulus.

  ## Filtre :
    Le filtre se fait sur les familles, on choisit la famille dans un menu déroulant
  
  ## Recherche :
    L'uitlisateur peut ecrire le nom d'un animal dans la recherche et validé, il y a aussi un système d'autocomplétion lorsqu'on écrit le nom

  
  