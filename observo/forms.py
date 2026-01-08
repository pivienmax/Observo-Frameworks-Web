from django.forms import ModelForm
from observo.models import *

class AnimalForm(ModelForm):
    class Meta:
        model = Animal
        fields = ["nom_commun", "nom_savant", "embranchement", "classe", "ordre", "sous_ordre", "famille", "genre", "statut_conservation", "description"]

