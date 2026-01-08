from django.urls import path
from django.views.generic import RedirectView
from . import views


urlpatterns = [
    path('', RedirectView.as_view(url='about', permanent=False), name='about'),
    path('about/', views.about, name='about'),
]
