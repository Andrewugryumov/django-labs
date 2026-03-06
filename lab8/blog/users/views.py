from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User


def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("archive")

        return render(request, "users/login.html", {"error": "Неверный логин или пароль"})

    return render(request, "users/login.html")


def logout_user(request):
    logout(request)
    return redirect("archive")


def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "").strip()

        if not username or not email or not password:
            return render(request, "users/register.html", {"error": "Не все поля заполнены"})

        if User.objects.filter(username=username).exists():
            return render(request, "users/register.html", {"error": "Пользователь с таким именем уже существует"})

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect("archive")

    return render(request, "users/register.html")
