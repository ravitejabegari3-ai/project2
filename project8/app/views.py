from django.shortcuts import render

# Create your views here.
def index(request):
     d={'name':'BEAGARI RAVITEJA','age':22,}

     return render(request,'index.html',context=d)