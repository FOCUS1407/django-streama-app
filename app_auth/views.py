from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout as lg
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import *


# function de d'authentification
def login_streama_tv(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            
            pwd = form.cleaned_data['pwd']
            print(pwd)
            user = authenticate(username=username, password=pwd)
            if user is not None:
                login(request,user)
                return redirect('home')  # redirection vers la page principal
            else:
                messages.error(request, "Nom utilisateur ou mot de passe incorrecte")
                return render(request, 'registration/login.html', {'form': form})
        else:
            for field in form.errors:
                form[field].field.widget.attrs['class'] += ' is-invalid'
            return render(request, 'registration/login.html', {'form': form})
    else:
        form = LoginForm()
        return render(request, 'registration/login.html', {'form': form})


# function de création de compte
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            pwd = form.cleaned_data['pwd']
            email = form.cleaned_data['email']
            user = User.objects.create_user(username=username,email=email,password=pwd)
            if user is not None:
                return redirect("login-streama_tv")  # redirection vers la page d'abonnement
            else:
                messages.error(request, 'Creation de compte échouée')
                return render(request, 'register.html', {'form': form})
        else:
            return render(request, 'register', {'form': form})
        return render(request, 'register.html', {})
    else:
        form = RegisterForm()
        return render(request, 'register.html', {'form': form})


# function pour faire un abonnement
@login_required
def abnonner(request):
    if request.method == 'POST':
        form = AbonnerForm(request.POST)
        if forms.is_valid():
            nom = form.cleaned_data['nom']
            prenom = form.cleaned_data['prenom']
            num_abonnem = form.cleaned_data['num_abonnem']
            user = User.objects.create_abonner(nom=nom, prenom=prenom, num_abonnem=num_abonnem)
            if user is not None:
                return redirect("home")  # redirection vers la page home
            else:
                messages.error(request, 'abonnement échouée')
                return render(request, 'user_admin/abonner.html', {'form': form})
        else:
            return render(request, 'user_admin/abonner.html', {'form': form})

    else:
        form = AbonnerForm()
        return render(request, 'user_admin/abonner.html', {'form': form})

    # function pour se déconnecter


def logout(request):
    lg(request)
    return redirect('login-streama_tv')
