from django.shortcuts import render
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from django.views.generic.edit import CreateView, UpdateView

from .models import (Serie, Episode, Film, )


def home(request):
    return render(request, "index.html")


class FilmListView(ListView):
    model = Film
    queryset = Film.objects.all()
    template_name = "film_list.html"

class FilmView(DetailView):
    model = Film
    template_name = "film_detail.html"


class SerieListView():
    "Retourne la list de tout les serie."
    pass


class SerieEpisodeView():
    """ Retourn un episode de serie. """
    pass


class SerieEpisodeListView():
    """ Retourn la list des épisodes de la serie."""
    pass
