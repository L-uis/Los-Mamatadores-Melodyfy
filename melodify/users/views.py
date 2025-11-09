from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .forms import RegistrationFormUser, LoginForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def register_user(request):
    if request.method == 'POST':
        form = RegistrationFormUser(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro exitoso. Ahora puedes iniciar sesión.")
            return redirect('login')
    else:
        form = RegistrationFormUser()
    return render(request, 'users/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Bienvenido, {user.username}!")
                return redirect('home')
            else:
                messages.error(request, "Nombre de usuario o contraseña incorrectos.")
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})

def user_home(request):
    return render(request, 'users/home.html')

@login_required
def user_logout(request):
    logout(request)
    messages.info(request, "Has cerrado sesión.")
    return redirect('login')