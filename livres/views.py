from django.shortcuts import render, redirect
from .models import Auteur, Livre, Lecteur
from .forms import AuteurForm, LivreForm, LecteurForm


# Afficher les listes

def liste_livres(request):
    livres = Livre.objects.all()
    return render(request, 'livres/livres.html', {'livres': livres})


def liste_auteurs(request):
    auteurs = Auteur.objects.all()
    return render(request, 'livres/auteurs.html', {'auteurs': auteurs})


def liste_lecteurs(request):
    lecteurs = Lecteur.objects.all()
    return render(request, 'livres/lecteurs.html', {'lecteurs': lecteurs})


# Créer un auteur

def creer_auteur(request):
    form = AuteurForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('auteurs')

    return render(request, 'livres/formulaire.html', {
        'form': form,
        'titre': 'Créer un auteur'
    })


# Créer un livre

def creer_livre(request):
    form = LivreForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('livres')

    return render(request, 'livres/formulaire.html', {
        'form': form,
        'titre': 'Créer un livre'
    })


# Créer un lecteur

def creer_lecteur(request):
    form = LecteurForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('lecteurs')

    return render(request, 'livres/formulaire.html', {
        'form': form,
        'titre': 'Créer un lecteur'
    })