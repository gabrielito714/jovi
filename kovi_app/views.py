from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render

from .forms import ClienteRegistroForm
from .models import ClienteRegistro


def home(request):
    if request.method == "POST":
        form = ClienteRegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("exito")
    else:
        form = ClienteRegistroForm()

    return render(request, "formulario.html", {"form": form})


def exito(request):
    return render(request, "exito.html")


def usuario_login(request):
    if request.user.is_authenticated:
        return redirect("usuario_registros")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("usuario_registros")
    else:
        form = AuthenticationForm()

    return render(request, "usuario_login.html", {"form": form})


@login_required
def usuario_logout(request):
    logout(request)
    return redirect("home")


@login_required
def usuario_registros(request):
    registros = ClienteRegistro.objects.all().order_by("-fecha_registro")
    return render(request, "usuario_registros.html", {"registros": registros})
