from django.shortcuts import render
from asgiref.sync import sync_to_async
from observo.models import *
from observo.forms import *
from django.http import HttpResponseRedirect, HttpResponseForbidden
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test   
from django.http import JsonResponse
import asyncio
import httpx
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

def is_admin(user):
    return user.is_superuser

def about(request):
    return render(request, 'about.html')

@sync_to_async
def get_user_async(request):
    return request.user

#Vue asynchrone
async def animal(request, animal_id):
    animal = await sync_to_async(Animal.objects.get)(pk=animal_id)
    image_url = None
    audio_url = None

    user = await get_user_async(request)
    
    if animal.nom_savant:

        nom_formatte = animal.nom_savant.replace(" ", "_")
        api_url = f"https://fr.wikipedia.org/api/rest_v1/page/summary/{nom_formatte}"
        #Pour pas que wikipedia bloque notre requete
        headers = {
            "User-Agent": "ObservoApp/1.0 (mon.email@exemple.com)" 
        }
    
        nom_formatte = animal.nom_savant.replace(" ", "_")
        async with httpx.AsyncClient() as client:
            # Fetch Image
            response = await client.get(
                f"https://fr.wikipedia.org/api/rest_v1/page/summary/{nom_formatte}",
                headers=headers,
                follow_redirects=True,
                timeout=10
                )
            if response.status_code == 200:
                data = response.json()
                if 'originalimage' in data:
                    image_url = data['originalimage']['source']
                elif 'thumbnail' in data:
                    image_url = data['thumbnail']['source']
                
            #Fetch du son avec l'api Wikimedia Commons
            commons_api = "https://commons.wikimedia.org/w/api.php"
            
            search_params = {
                "action": "query",
                "list": "search",
                "srsearch": f"{animal.nom_savant} filetype:audio",
                "srnamespace": "6",
                "format": "json",
                "srlimit": 1 
            }
                
            resp_search = await client.get(commons_api, params=search_params, headers=headers)
            search_data = resp_search.json()
            print(f"Commons Search Result: {search_data}")
                    
            file_title = None
        
            if search_data.get('query', {}).get('search'):
                for result in search_data['query']['search']:
                    title = result['title'].lower()
                    if title.endswith(('.ogg', '.mp3', '.wav', '.flac')):
                        file_title = result['title']
                        break

            filtrer = ["pronunciation", "prononciation", "spoken", "fr-", "en-", "de-", "nl-", "wiki", "article"]

            for res in search_data['query']['search']:
                titre = res['title'].lower()
                if any(mot in titre for mot in filtrer):
                    continue
                file_title = res['title']
                break
            
            if file_title:
                        
                url_params = {
                    "action": "query",  
                    "titles": file_title,
                    "prop": "imageinfo",
                    "iiprop": "url",
                    "format": "json"
                }
                resp_url = await client.get(commons_api, params=url_params, headers=headers)
                url_data = resp_url.json()
                            
                pages = url_data.get('query', {}).get('pages', {})
                for pid in pages:
                    if 'imageinfo' in pages[pid]:
                        audio_url = pages[pid]['imageinfo'][0]['url']
                        break

    return await sync_to_async(render)(request, 'animal.html', {
        "animal": animal, 
        "image_url": image_url,
        "audio_url": audio_url,
        "user": user
    })

def animal_list(request):
    base_queryset = Animal.objects.all().order_by('nom_commun')
    query = request.GET.get('q')
    famille_filter = request.GET.get('famille')
    if famille_filter:
        base_queryset = base_queryset.filter(famille=famille_filter)
    all_names = base_queryset.values_list('nom_commun', flat=True).distinct()
    animals = base_queryset
    if query:
        animals = animals.filter(nom_commun__icontains=query)
    familles = Animal.objects.values_list('famille', flat=True).distinct().order_by('famille')
    return render(request, 'animal_list.html', {
        'animals': animals,
        'query': query,
        'all_names': all_names,
        'familles': familles,         
        'selected_famille': famille_filter
    })

@user_passes_test(is_admin)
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

@user_passes_test(is_admin)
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

@user_passes_test(is_admin)
def deleteAnimal(request, animal_id):
    animal = Animal.objects.get(pk=animal_id)
    if request.method == "POST":
        animal.delete()
        return HttpResponseRedirect('/animals')
    return render(request, "deleteAnimal.html", {"animal": animal})

@login_required
def afficherDetailsObservation(request, observation_id):
    observation = Observ.objects.get(pk=observation_id)
    if observation.auteur != request.user and not request.user.is_superuser:
        return HttpResponseForbidden("Vous n'avez pas le droit d'accéder à cette observation.")
    return render(request, 'detailsObserv.html', {"observation": observation})

@login_required
def afficherObservations(request):
    if request.user.is_superuser:
        observations = Observ.objects.all()
    else:
        observations = Observ.objects.filter(auteur=request.user)
    
    # filtre par animal
    animal_id = request.GET.get('animal')
    if animal_id:
        observations = observations.filter(animal_id=animal_id)
    
    # Filtre par auteur (que pour les admin)
    if request.user.is_superuser:
        auteur_id = request.GET.get('auteur')
        if auteur_id:
            observations = observations.filter(auteur_id=auteur_id)
    
    # filtre par periode
    periode = request.GET.get('periode')
    if periode:
        date_limite = timezone.now() - timedelta(days=int(periode))
        observations = observations.filter(date__gte=date_limite)
    
    # Tri par date
    tri_date = request.GET.get('tri_date', '-date')
    observations = observations.order_by(tri_date)
    
    animals = Animal.objects.all().order_by('nom_commun')
    
    # Liste des auteurs
    if request.user.is_superuser:
        auteurs = User.objects.filter(observ__isnull=False).distinct().order_by('username')
    else:
        auteurs = None
    
    context = {
        'observations': observations,
        'animals': animals,
        'auteurs': auteurs,
    }
    
    return render(request, 'observations.html', context)

@login_required
def newObservation(request):
    if request.method == "POST":
        form = ObservForm(request.POST)
        if form.is_valid():
            newObs = form.save(commit=False)
            newObs.auteur = request.user
            newObs.save()
            return HttpResponseRedirect(f"/observs/{newObs.id}")
    else:
        #Si on essaye d'ajouter une observation depuis la liste des animaux on ouvre le formulaire deja rempli
        initial_data = {}
        if 'animal' in request.GET:
            initial_data['animal'] = request.GET.get('animal')
        form = ObservForm(initial=initial_data)
    return render(request, "new_Observ.html", {"form": form, "button_label": "Ajouter"})

@login_required
def deleteObservation(request, observation_id):
    observation = Observ.objects.get(pk=observation_id)
    if observation.auteur != request.user and not request.user.is_superuser:
        return HttpResponseForbidden("Vous n'avez pas le droit d'accéder à cette observation.")
    if request.method == "POST":
        observation.delete()
        return HttpResponseRedirect('/observs')
    return render(request, "deleteObservation.html", {"observation": observation})

@login_required
def editObservation(request, observation_id):
    observation = get_object_or_404(Observ, pk=observation_id)
    if observation.auteur != request.user and not request.user.is_superuser:
        return HttpResponseForbidden("Vous n'avez pas le droit d'accéder à cette observation.")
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