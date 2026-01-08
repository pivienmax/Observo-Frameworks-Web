from django.shortcuts import render
from observo.models import *


def about(request):
    return render(request, 'about.html')

def animal(request, animal_id):
    animal = Animal.objects.get(pk=animal_id)
    return render(request, 'animal.html', {"animal": animal})

def animal_list(request):
    animals = Animal.objects.all()
    return render(request, 'animal_list.html', {'animals': animals})
