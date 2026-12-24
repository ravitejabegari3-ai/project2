from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>rohit is captain of MI</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>hardhik is vicecaptain of MI</h1>')
