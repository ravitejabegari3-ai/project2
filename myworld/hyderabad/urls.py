from django.urls import path
from hyderabad.views import *
app_name='hyderabad'
urlpatterns = [
    path('hyderabad/',hyderabad,name='hyderabad'),
]