from django.shortcuts import render
from django.http import HttpResponse,request

def hello(request):
    return HttpResponse("This is my new app")

def toc(request):
    return HttpResponse("here is all new app")

def app1(request):
    return render(request,'chai1.html')