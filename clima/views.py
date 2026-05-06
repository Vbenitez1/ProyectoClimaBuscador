from django.shortcuts import render
from django.conf import settings
from django.http import JsonResponse
from .services import obtener_clima


def inicio(request):
    resultado = obtener_clima("Asuncion", settings.API_KEY)
    return render(request, "clima/inicio.html", resultado)


def clima_api(request):
    lat = request.GET.get("lat")
    lon = request.GET.get("lon")

    if not lat or not lon:
        return JsonResponse({
            "error": "Coordenadas inválidas"
        }, status=400)

    coordenadas = f"{lat},{lon}"

    resultado = obtener_clima(coordenadas, settings.API_KEY)

    return JsonResponse(resultado)