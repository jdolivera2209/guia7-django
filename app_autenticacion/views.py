from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse


def autenticacion(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario:
            login(request, usuario)
            return redirect('inicio')
        else:
            return HttpResponse("Credenciales inválidas")

    return render(
        request,
        'app_autenticacion/autenticacion.html'
    )


@login_required
def inicio(request):
    return HttpResponse(
        "<h1>Bienvenido al sistema</h1>"
    )


def cerrar_sesion(request):
    logout(request)
    return redirect('autenticacion')