from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required

# Create your views here.


def register(request):
    if request.method == 'POST':
        try:
            u = User.objects.get(username=request.POST['username'])
            return render(request, 'register.html', {'error': 'username already exists'})
        except User.DoesNotExist:
            u = User.objects.create(
                first_name=request.POST['fname'],
                last_name=request.POST['lname'],
                email=request.POST['email'],
                username=request.POST['username'],
            )
            u.set_password(request.POST['password'])
            u.save()
            return redirect('login') # Clean transition to login view
    return render(request, 'register.html')

@login_required(login_url='login')
def logout_(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def profile(request):
    return render(request, 'profile.html')
