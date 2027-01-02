from django.urls import path
from . import views

urlpatterns = [
    path('', views.personal_training_enquiry, name='personal_training_enquiry'),
]