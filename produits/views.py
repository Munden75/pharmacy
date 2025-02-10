from django.shortcuts import render, redirect
from .models import *
from django.views.generic import ListView, CreateView
from django.contrib import messages
from datetime import datetime
from .forms import *
from django.urls import reverse_lazy

# liste des produits
class displayProducts(ListView):
    # affichage du template
    template_name = 'produits/index.html'
    # récupération des données
    queryset = Products.objects.all()

# ajout des produits
class AddProduct(CreateView):
    # utilisation du modèle
    model = Products
    # spécification du formulaire
    form_class = AddProducts
    # affichage du template
    template_name = 'produits/adding.html'
    # redirection vers la page accueil
    success_url = reverse_lazy('produits:index')
