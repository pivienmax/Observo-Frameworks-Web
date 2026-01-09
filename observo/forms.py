from django.forms import ModelForm, DateTimeInput, BooleanField
from observo.models import *
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class AnimalForm(ModelForm):
    class Meta:
        model = Animal
        fields = ["nom_commun", "nom_savant", "embranchement", "classe", "ordre", "sous_ordre", "famille", "genre", "statut_conservation", "description"]

class ObservForm(ModelForm):
    class Meta:
        model = Observ
        exclude = ['auteur']
        fields = ["animal", "date", "latitude", "longitude", "description"]

        # pour que l'utilisateur puisse mettre la date et l'heure sans devoir savoir exactement le format
        widgets = {
            'date': DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class SignUpForm(UserCreationForm):
    est_admin = BooleanField(
        required=False, 
        label="Je suis administrateur"
    )

    class Meta:
        model = User
        fields = ['username']

    def save(self, commit=True):
        user = super().save(commit=False)
        if self.cleaned_data['est_admin']:
            user.is_staff = True
            user.is_superuser = True
        if commit:
            user.save()
        return user