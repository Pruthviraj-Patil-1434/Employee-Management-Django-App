from django.contrib import admin
from django.urls import path
from .views import *


urlpatterns = [
    path('about',about,name='about'),
    path('home',home,name='data'),
    path('service',service,name='service')
]