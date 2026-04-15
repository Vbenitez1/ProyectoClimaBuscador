from django.shortcuts import render
from django.conf import settings
from .services import obtener_clima


def inicio(request):
    ciudad = request.GET.get("ciudad", "").strip()

    if not ciudad:
        ciudad = "Asuncion"

    resultado = obtener_clima(ciudad, settings.API_KEY)

    if resultado.get("error"):
        contexto = {
            "error": resultado["error"],
            "ciudad": ciudad
        }
    else:
        contexto = resultado

    return render(request, "clima/inicio.html", contexto)