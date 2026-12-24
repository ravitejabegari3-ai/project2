from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def ravi(request):
    return HttpResponse('ravi graduated in 2026')

def teja(request):
    return HttpResponse('<h1><marquee>teja lives in banglore</marquee></h1>')