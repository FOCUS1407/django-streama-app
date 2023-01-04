from django.shortcuts import render


# from .models import Categorie

def home(request):
    return render(request, "index.html")
