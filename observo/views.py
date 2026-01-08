from django.shortcuts import render
from observo.models import *
from observo.forms import *
from django.http import HttpResponseRedirect



def about(request):
    return render(request, 'about.html')

def animal(request, animal_id):
    animal = Animal.objects.get(pk=animal_id)
    return render(request, 'animal.html', {"animal": animal})

def animal_list(request):
    animals = Animal.objects.all()
    return render(request, 'animal_list.html', {'animals': animals})

def newAnimal(request):
    if request.method == "POST":
        form = AnimalForm(request.POST)
        if form.is_valid():
            newAni = form.save(commit=False)
            newAni.save()
            return HttpResponseRedirect(f"/animals/{newAni.id}")
    else:
        form = AnimalForm()
    return render(request, "new_Animal.html", {"form": form, "button_label": "Ajouter"})