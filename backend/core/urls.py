
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
     path('about/', views.about, name='about'),
     path('facilities/', views.facilities, name='facilities'),
     path('programs/', views.fitness_programs, name='fitness_programs'),
     path('coaching/', views.coaching, name='coaching'),
     path('contact/',views.contact,name='contact'),
]
