from django.urls import path
from . import views
urlpatterns=[
    path('',views.hello),
    path('toc',views.toc),
    path('app1',views.app1),
]