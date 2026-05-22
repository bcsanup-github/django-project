# marketplace/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Job  # <-- 1. Added this import so Job works!

def job_feed(request):
    query = request.GET.get('search')
    if query:
        jobs = Job.objects.filter(title__icontains=query) | Job.objects.filter(description__icontains=query)
    else:
        jobs = Job.objects.all().order_by('-created_at')
        
    return render(request, 'marketplace/job_feed.html', {'jobs': jobs})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():  # <-- 2. Fixed the typo here!
            user = form.save()
            login(request, user)
            return redirect('job_feed')
    else:
        form = UserCreationForm()
    return render(request, 'marketplace/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('job_feed')
    else:
        form = AuthenticationForm()
    return render(request, 'marketplace/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('job_feed')
