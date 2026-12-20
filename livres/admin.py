from django.contrib import admin
from .models import Auteur, Livre, Lecteur

admin.site.register(Auteur)
admin.site.register(Livre)
admin.site.register(Lecteur)
