from django.shortcuts import render
from django.http import request

# Create your views here.
def home(request):
    students = [
        {"name": "John Doe", "email": "john@example.com", "marks": 85},
        {"name": "Jane Smith", "email": "jane@example.com", "marks": 90},
        {"name": "Sam Brown", "email": "sam@example.com", "marks": 78},
    ]
    return render(request, 'home.html', {'students': students})