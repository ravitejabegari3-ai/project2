from django.urls import path
from mi.views import *
app_name='somethingRaviteja'

urlpatterns = [
    path('captain/',captain ,name='captain'),

]