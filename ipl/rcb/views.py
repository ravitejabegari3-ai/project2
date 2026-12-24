from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>virat is captain of RCB</h1>')

def vicecaptain(requset):
    return HttpResponse('<h1>ABD is vicecaptain of RCB</h1>')
