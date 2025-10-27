# project urls.py file 
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls), # admin url
    path('', include('books.urls')),  #root app url
]