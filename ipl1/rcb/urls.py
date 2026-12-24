from django.urls import path 
from rcb.views import *
app_name='somethingsomething'

urlpatterns = [
    path('captain/',captain ,name='captain'),
]