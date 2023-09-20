from django import views
from django.urls import path
from .views import (FilmListView, FilmView, home, add_to_watchlist, get_user_watchlist, SerieListView,
                    get_series_episodes,UserBackofficeView,AdminBackofficeView,SerieView)

urlpatterns = [
    path(" ",home,name="home"),
    path("my-backoffice",UserBackofficeView.as_view(),name="my-backoffice"),
    path("my-admin",AdminBackofficeView.as_view(),name="my-admin"),
    # Film views
    path("films/", FilmListView.as_view(), name='film-list'),
    path('series/',SerieListView.as_view(),name='serie-list'),
    path("films/<slug:slug>/", FilmView.as_view(), name='film-detail'),
    path("watchlist/<int:user>",get_user_watchlist,name="watchlist"),
    path("watchlist/",add_to_watchlist,name="add_to_watchlist"),
    path("series/<int:pk>/",SerieView.as_view(),name="serie-detail")
    
]