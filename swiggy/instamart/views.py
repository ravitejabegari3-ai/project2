from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def grocery(request):
    return HttpResponse('<h1>Grocery Items</h1>')
