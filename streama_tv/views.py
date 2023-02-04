from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from django.urls import reverse
from django.conf import settings
from django.views.generic.edit import CreateView, UpdateView
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import (Serie, Episode, Film, )
from .models import Subscription


def check_user_sub_active(user):
    """ Check if the user subscription is active. """
    from .models import Subscription
    return Subscription.objects.get(user=user, is_active=True)


class CheckUserSubMixin(UserPassesTestMixin):
   # raise_exception = False
   # print(reverse("abonner"))
    login_url = "/auth/abonner/"
    def test_func(self):
        return Subscription.objects.filter(user=self.request.user, is_active=True).exists()



def home(request):
    serie = Serie.objects.all().prefetch_related()
    print(serie)
    return render(request, context={
        'film_list': Film.objects.all().prefetch_related(),
        'serie_list': Serie.objects.all().prefetch_related()
    }, template_name="frontend/index.html")


class FilmListView(CheckUserSubMixin, ListView):
    model = Film
    queryset = Film.objects.all()
    template_name = "frontend/film_list.html"


class FilmView(DetailView):
    model = Film
    template_name = "frontend/film_detail.html"


class SerieListView():
    "Retourne la list de tout les serie."
    pass


class SerieEpisodeView():
    """ Retourn un episode de serie. """
    pass


class SerieEpisodeListView():
    """ Retourn la list des épisodes de la serie."""
    pass
