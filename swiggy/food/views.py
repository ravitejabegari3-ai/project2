from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def biryani(request):
    return HttpResponse('<h1>hydearbad dum biryani</h1>')

