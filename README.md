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