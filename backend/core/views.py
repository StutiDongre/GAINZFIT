
from django.shortcuts import render

def home(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def facilities(request):
    return render(request, 'facilities.html')
def fitness_programs(request):
    return render(request, 'programs.html')
def coaching(request):
    return render(request, 'coaching.html')
from django.shortcuts import render, redirect
from django.contrib import messages
from enquiries.models import Enquiry


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        if name and email and phone and message:
            Enquiry.objects.create(
                name=name,
                email=email,
                phone=phone,
                message=message
            )

            messages.success(request, 'Your enquiry has been submitted successfully!')
            return redirect('contact')

        messages.error(request, 'Please fill in all the fields.')

    return render(request, 'contact.html')
