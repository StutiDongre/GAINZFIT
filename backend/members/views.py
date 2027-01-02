from django.shortcuts import render, redirect
from django.contrib import messages
from .models import MembershipEnquiry


def membership_enquiry(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        membership_type = request.POST.get('membership_type')
        message = request.POST.get('message')

        MembershipEnquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            membership_type=membership_type,
            message=message
        )

        messages.success(
            request,
            'Your membership enquiry has been submitted successfully!'
        )
        return redirect('membership_enquiry')

    return render(request, 'membership_enquiry.html')
