from django import forms
from django.forms.models import ModelForm

class LoginForm(forms.Form):
    username = forms.CharField(label="Nom utilisateur",widget=forms.TextInput(attrs={'class':'form-control'}))
    pwd = forms.CharField(label="Mot de passe",widget=forms.PasswordInput(attrs={'class':'form-control'}))

class RegisterForm(forms.Form):
    username = forms.CharField(label="Nom utilisateur",widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.CharField(label="email",widget=forms.TextInput(attrs={'class':'form-control'}))
    pwd = forms.CharField(label="Mot de passe",widget=forms.PasswordInput(attrs={'class':'form-control'}))
    pwd_confirm = forms.CharField(label="Comfirmer le mot de passe",widget=forms.PasswordInput(attrs={'class':'form-control'})) 

class AbonnerForm(forms.Form):
    prenom = forms.CharField(label="prénom",widget=forms.TextInput(attrs={'class':'form-control'}))
    nom = forms.CharField()
    numero = forms.CharField()


class FormAbonment(forms.ModelForm):
    pass
