
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login,  logout, get_user_model

User = get_user_model()


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("register")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful!")
        return redirect("login")

    return render(request, "accounts/register.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        account = User.objects.filter(email=email).first()

        if account:
            user = authenticate(
                request,
                username=account.username,
                password=password
            )

            if user is not None:
                login(request, user)
                messages.success(request, "Login successful!")
                return redirect("dashboard")

        messages.error(request, "Invalid email or password.")
        return redirect("login")

    return render(request, "accounts/login.html")


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    return render(request, "accounts/dashboard.html")
def home_view(request):
    return render(request , "accounts/index.html")

def logout_view(request):
    logout(request)
    messages.success(request , "Logged out successfully!")
    return redirect("login")