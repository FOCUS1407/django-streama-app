from django.urls import path
from .views import *
urlpatterns=[
    path('login/',login_streama_tv,name= 'login-streama_tv'),
    path('register/',register,name='register'),
    path('abonner/',abnonner,name='abonner'),
    path('logout/',logout,name='logout'),
]