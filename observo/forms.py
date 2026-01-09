from django.forms import ModelForm, DateTimeInput
from observo.models import *

class AnimalForm(ModelForm):
    class Meta:
        model = Animal
        fields = ["nom_commun", "nom_savant", "embranchement", "classe", "ordre", "sous_ordre", "famille", "genre", "statut_conservation", "description"]

class ObservForm(ModelForm):
    class Meta:
        model = Observ
        fields = ["animal", "date", "latitude", "longitude", "description"]

        # pour que l'utilisateur puisse mettre la date et l'heure sans devoir savoir exactement le format
        widgets = {
            'date': DateTimeInput(attrs={'type': 'datetime-local'}),
        }