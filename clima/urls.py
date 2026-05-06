from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('api/clima/', views.clima_api, name='clima_api'),
]