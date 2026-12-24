from django.urls import path
from banglore.views import *
app_name='banglore'
urlpatterns = [
    path('banglore/',banglore,name='banglore'),
]