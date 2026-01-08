from django.contrib import admin
from .models import Animal

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ('nom_commun', 'nom_savant', 'statut_conservation', 'famille')
    search_fields = ('nom_commun', 'nom_savant')
