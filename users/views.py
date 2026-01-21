from django.contrib.auth import login, authenticate, logout
from django.shortcuts import render, redirect

from users.models import CustomUser


def LogoutView(request):
    logout(request)
    return redirect('catalog:home')


def RegisterView(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get("email")
        password = request.POST.get("password")

        if CustomUser.objects.filter(email=email).exists():
            return render(request, 'users/register.html')

        CustomUser.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        return redirect('users:login')

    return render(request, 'users/register.html')


def LoginView(request):
    if request.method == 'POST':
        email = request.POST.get("email")
        password = request.POST.get("password")

        if not email or not password:
            return render(request, 'users/login.html')

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('catalog:home')

    return render(request, 'users/login.html')
