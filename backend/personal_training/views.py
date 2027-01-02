from django.shortcuts import render, redirect
from django.contrib import messages
from .models import PersonalTrainingEnquiry


def personal_training_enquiry(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        PersonalTrainingEnquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        messages.success(request, 'Your personal training enquiry has been submitted successfully!')
        return redirect('personal_training_enquiry')

    return render(request, 'personal_training.html')
