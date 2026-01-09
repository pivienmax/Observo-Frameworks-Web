from django.urls import path
from django.views.generic import RedirectView
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', RedirectView.as_view(url='about', permanent=False), name='about'),
    path('about/', views.about, name='about'),
    path("animals/<int:animal_id>/", views.animal, name="animal"),
    path("animals/", views.animal_list, name="animal_list"),
    path("new_animal/", views.newAnimal, name="newAnimal"),
    path("delete_animal/<int:animal_id>/", views.deleteAnimal, name="deleteAnimal"),
    path("change_animal/<int:animal_id>/", views.editAnimal, name="editAnimal"),
    path("observs/<int:observation_id>/", views.afficherDetailsObservation, name="afficherDetailsObservation"),
    path("observs/", views.afficherObservations, name="afficherObservations"),
    path("new_observ/", views.newObservation, name="newObservation"),
    path("delete_observ/<int:observation_id>/", views.deleteObservation, name="deleteObservation"),
    path("change_observ/<int:observation_id>/", views.editObservation, name="editObservation"),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/about'), name='logout'),
]
