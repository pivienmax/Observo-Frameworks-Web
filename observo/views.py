from django.shortcuts import render
from observo.models import *


def about(request):
    return render(request, 'about.html')

def animal(request, animal_id):
    animal = Animal.objects.get(pk=animal_id)
    return render(request, 'animals.html', {"animal": animal})