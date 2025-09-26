from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('usuarios/', views.lista_usuarios, name='usuarios'),
    path('usuarios/crear/', views.crear_usuario, name='crear_usuario'),
    path('videos/', views.lista_videos, name='videos'),
    path('videos/crear/', views.crear_video, name='crear_video'),
]
