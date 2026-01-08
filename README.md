Kyllian BUFFAUT 22011660    L3 INGE
Vivien BRIOUL 22302720      L3 INGE
Corentin FELLOUH 22303698   L3 INGE
Zakaria DIAZ                L3 INGE

commandes Django :

django-admin startproject cc2
cd cc2
python manage.py startapp observo
python manage.py migrate
python manage.py runserver 0.0.0.0:8000

Q1 :
Conception des attributs

Modèle Animal :
`conservation_status` : `CharField` avec `choices`. Les valeurs possibles de l'IUCN sont finies (EX, EW, CR, EN, VU, NT, LC, DD, NE).
Classification (famille, genre, etc.) : `CharField`.

Modèle Observation :
- `date` : `DateTimeField` pour stocker la date et l'heure précises.
- `latitude` : `DecimalField` (max_digits=9, decimal_places=6) Suffisant assez bonne precision GPS.
- `longitude` : `DecimalField` (max_digits=9, decimal_places=6)
- `animal` : `ForeignKey` vers le modèle `Animal` (relation 1..*, un animal peut être observé plusieurs fois)
- `description` : `TextField`