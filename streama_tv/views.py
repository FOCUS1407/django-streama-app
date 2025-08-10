import json

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import UserPassesTestMixin
from django.core.handlers.wsgi import WSGIRequest
from django.http import JsonResponse, Http404, HttpResponse, HttpRequest
from django.shortcuts import render
from django.utils.datetime_safe import datetime
from django.views.generic import TemplateView
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import (CancelledSubscription, Serie, Film, FilmWatchList, SerieWatchList, WatchList, Subscription, BackgroundVideo, )


def check_user_sub_active(user):
    """ Check if the user subscription is active. """
    from .models import Subscription
    return Subscription.objects.get(user=user, is_active=True)


class UserBackofficeView(TemplateView):
    """
    return user backoffice 
    """
    template_name="user_backoffice/index.html"

class AdminBackofficeView(TemplateView):
    """
    return admin backoffice 
    """
    template_name="admin_backoffice/index.html"
  
@login_required
def add_to_watchlist(request,user,film=None,serie=None):
    """ Add serie and  to watch list. """
    if request.method == "POST":
        user = request.user
        film = request.POST.get("film") or  None
        serie = request.POST.get("serie") or None
        if user is not None:
            # add film to watch list
            if film is not None:
                add_to = FilmWatchList(user=user, film=film, )
                add_to.save()
                add_to.watchlist_set.add(add_to).save()
            # add serie to watchlist
            if serie is not None:
                add_to_serie = SerieWatchList(user=user, serie=serie)
                add_to_serie.save()
                add_to_serie.watchlist_set.add(add_to_serie).save()

@login_required
def get_user_watchlist(request,user):
    """ Return user watchlist. """
    watchList = WatchList.objects.filter(user=user)
    return render(request,"frontend/watchlist.html",
                  {"watchlist":watchList})

def search(request,query):
    """ Perform search"""
    pass

@login_required
def get_user_subscriptions(request,user):
    """ Return used subscriptions"""
    data = Subscription.objects.filter(user=user).reverse()
    return JsonResponse(data=json.dumps(data))

@login_required
def cancel_subscription(request,subscription_id):
    """ Cancel a subscription"""
    is_cancelled = False
    if subscription_id is not None:
        try:
            to_cancel = Subscription.objects.get(
                id=subscription_id
            )
            to_cancel.is_cancelled= True
            to_cancel.cancelled_date = datetime.now()
            to_cancel.is_active=True
            to_cancel.save()
            # todo : add subscription to the model
        except Subscription.DoesNotExist:
            pass
        #TODO : IMP CANCEL SUBCRIPTION TEMP
        return render(request,"frontend/cancel_sub.html")

@login_required
def list_user_cancelled_sub(request):
    """ return the list of the subs cancel by the user"""
    return render(request,"frontend/sub_can_list.html",{
        'cl_list':CancelledSubscription.objects.filter(user=request.user,
                                                       is_approved=True)
    })

def list_all_sub(request):
    """
    return all the subs by the users.
    """
    return render(request,"frontend/list_sub.html",{
        'sub_list':Subscription.objects.filter(user=request.user)
    })

class CheckUserSubMixin(UserPassesTestMixin):
    # raise_exception = False
    # print(reverse("abonner"))
    login_url = "/auth/abonner/"

    def test_func(self):
        return Subscription.objects.filter(user=self.request.user, is_active=True).exists()


def home(request):
    return render(request, context={
        'film_list': Film.objects.all(),
        'serie_list': Serie.objects.all(),
        'bg_video':BackgroundVideo.objects.all().last()
    }, template_name="frontend/index.html")


class FilmListView(ListView):
    paginate_by = 4
    model = Film
    queryset = Film.objects.all()
    template_name = "frontend/films/list.html"


class FilmView(DetailView):
    """ Return the detail of films"""
    model = Film
    template_name = "frontend/films/detail.html"


class SerieListView(ListView):
    paginate_by = 4
    model = Serie
    queryset = Serie.objects.all()
    template_name = "frontend/series/list.html"
    
class SerieView(DetailView):
    model = Serie
    template_name = "frontend/series/detail.html"

#class SerieListView(DetailView):
 #   paginae_by = 4
  #  model = Serie
   # queryset = Serie.objects.all()
    #template_name = "frontend/series/detail.html"

def get_series_episodes(request,serie_id):
    if request.method == "GET":
        print(request.content_params.get("name"))
        return HttpResponse('Hola')

# Dans votre fichier views.py de l'application concernée

def register_view(request):
    if request.method == 'POST':
        # Crée une instance de formulaire avec les données POST
        form = UserCreationForm(request.POST)
        
        # is_valid() vérifie toutes les règles : mots de passe qui correspondent,
        # nom d'utilisateur non existant, etc.
        if form.is_valid():
            form.save()  # Crée et sauvegarde le nouvel utilisateur
            username = form.cleaned_data.get('username')
            messages.success(request, f"Votre compte '{username}' a été créé ! Vous pouvez maintenant vous connecter.")
            return redirect('login') # Redirigez vers la page de connexion
    else:
        # Si la requête est GET, on affiche un formulaire vide
        form = UserCreationForm()
        
    # Si le formulaire n'est pas valide (ex: username déjà pris),
    # la page est ré-affichée avec le formulaire contenant les erreurs.
    return render(request, 'registration/register.html', {'form': form})
