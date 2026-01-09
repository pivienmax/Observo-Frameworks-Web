from django.db import models
from django.contrib.auth.models import User

class Animal(models.Model):
    IUCN_STATUS = [
        ('EX', 'Éteint'),
        ('EW', 'Éteint à l\'état sauvage'),
        ('CR', 'En danger critique'),
        ('EN', 'En danger'),
        ('VU', 'Vulnérable'),
        ('NT', 'Quasi menacé'),
        ('LC', 'Préoccupation mineure'),
        ('DD', 'Données insuffisantes'),
        ('NE', 'Non évalué'),
    ]

    nom_commun = models.CharField(max_length=100)
    nom_savant = models.CharField(max_length=100)
    
    embranchement = models.CharField(max_length=100)
    classe = models.CharField(max_length=100)
    ordre = models.CharField(max_length=100)
    sous_ordre = models.CharField(max_length=100, blank=True, null=True)
    famille = models.CharField(max_length=100)
    genre = models.CharField(max_length=100)
    
    statut_conservation = models.CharField(max_length=2, choices=IUCN_STATUS, default='NE')
    description = models.TextField()

    def __str__(self):
        return self.nom_commun

class Observ(models.Model):
    
    date = models.DateTimeField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE)
    description = models.TextField()
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.animal.nom_commun
