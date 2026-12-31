
from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def programs(request):
    return render(request, 'core/programs.html')

def workouts(request):
    return render(request, 'core/workouts.html')

def coaches(request):
    return render(request, 'core/coaches.html')

def contact(request):
    return render(request, 'core/contact.html')
