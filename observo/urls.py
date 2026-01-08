from django.urls import path
from django.views.generic import RedirectView
from . import views


urlpatterns = [
    path('', RedirectView.as_view(url='about', permanent=False), name='about'),
    path('about/', views.about, name='about'),
    path("animals/<int:animal_id>/", views.animal, name="animal"),
    path("animals/", views.animal_list, name="animal_list"),
    path("new_animal/", views.newAnimal, name="newAnimal")
]
