from django.shortcuts import render
from observo.models import *
from observo.forms import *
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login   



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


def editAnimal(request, animal_id):
    animal = get_object_or_404(Animal, pk=animal_id)
    if request.method == "POST":    
        form = AnimalForm(request.POST, instance=animal)
        if form.is_valid():
            ani = form.save(commit=False)
            ani.save()
            return redirect("animal", animal_id=animal_id)
    else:
        form = AnimalForm(instance=animal)
    return render(request, "new_Animal.html", {"form": form, "button_label": "Modifier"})


def deleteAnimal(request, animal_id):
    animal = Animal.objects.get(pk=animal_id)
    if request.method == "POST":
        animal.delete()
        return HttpResponseRedirect('/animals')
    return render(request, "deleteAnimal.html", {"animal": animal})


def afficherDetailsObservation(request, observation_id):
    observation = Observ.objects.get(pk=observation_id)
    return render(request, 'detailsObserv.html', {"observation": observation})


def afficherObservations(request):
    observations = Observ.objects.all()
    return render(request, 'observations.html', {'observations': observations})

def newObservation(request):
    if request.method == "POST":
        form = ObservForm(request.POST)
        if form.is_valid():
            newObs = form.save(commit=False)
            newObs.save()
            return HttpResponseRedirect(f"/observs/{newObs.id}")
    else:
        #Si on essaye d'ajouter une observation depuis la liste des animaux on ouvre le formulaire deja rempli
        initial_data = {}
        if 'animal' in request.GET:
            initial_data['animal'] = request.GET.get('animal')
        form = ObservForm(initial=initial_data)
    return render(request, "new_Observ.html", {"form": form, "button_label": "Ajouter"})


def deleteObservation(request, observation_id):
    observation = Observ.objects.get(pk=observation_id)
    if request.method == "POST":
        observation.delete()
        return HttpResponseRedirect('/observs')
    return render(request, "deleteObservation.html", {"observation": observation})


def editObservation(request, observation_id):
    observation = get_object_or_404(Observ, pk=observation_id)
    if request.method == "POST":    
        form = ObservForm(request.POST, instance=observation)
        # Pour pas pouvoir modifier l'animal, mais juste la consultation
        form.fields['animal'].disabled = True
        if form.is_valid():
            obs = form.save(commit=False)
            obs.save()
            return redirect("afficherObservations")
    else:
        form = ObservForm(instance=observation)
        form.fields['animal'].disabled = True
    return render(request, "new_Observ.html", {"form": form, "button_label": "Modifier"})

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('animal_list')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})