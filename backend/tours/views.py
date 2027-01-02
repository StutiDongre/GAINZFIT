from django.shortcuts import render
def book_tour(request):
    return render(request, 'tour.html')
