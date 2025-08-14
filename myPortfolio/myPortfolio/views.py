from django.http import request, HttpResponse
from django.shortcuts import render

def intro(request):
    return render(request,'index.html')

def education(request):
    return render(request,'education.html')

def skills(request):
    return render(request,'skills.html')

def projects(request):
    return render(request,'projects.html')