from django.shortcuts import render, redirect
from .models import Usuario, Video
from .forms import UsuarioForm, VideoForm

def home(request):
    return render(request, 'core/home.html')

def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'core/usuarios.html', {'usuarios': usuarios})

def lista_videos(request):
    videos = Video.objects.all()
    return render(request, 'core/videos.html', {'videos': videos})

def crear_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('usuarios')
    else:
        form = UsuarioForm()
    return render(request, 'core/form_usuario.html', {'form': form})

def crear_video(request):
    if request.method == 'POST':
        form = VideoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('videos')
    else:
        form = VideoForm()
    return render(request, 'core/form_video.html', {'form': form})
