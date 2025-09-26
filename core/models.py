from django.db import models
from django.utils import timezone

class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    curso = models.CharField(max_length=50)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Video(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    url = models.URLField()
    fecha_subida = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)  # <- aquí agregamos la relación

    def __str__(self):
        return self.titulo

class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['titulo', 'descripcion', 'url', 'usuario']  # Ahora sí existe
