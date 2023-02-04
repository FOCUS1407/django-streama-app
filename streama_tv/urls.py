from django import views
from django.urls import path
from .views import (FilmListView,FilmView,home)

urlpatterns = [
    path("",home,name="home"),
    # Film views
    path("films/", FilmListView.as_view(), name='film-list'),
    path("films/<int:pk>/", FilmView.as_view(), name='film-detail'),

]