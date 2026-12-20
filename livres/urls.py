from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_livres, name='livres'),
    path('auteurs/', views.liste_auteurs, name='auteurs'),
    path('lecteurs/', views.liste_lecteurs, name='lecteurs'),

    path('creer-auteur/', views.creer_auteur, name='creer_auteur'),
    path('creer-livre/', views.creer_livre, name='creer_livre'),
    path('creer-lecteur/', views.creer_lecteur, name='creer_lecteur'),
]