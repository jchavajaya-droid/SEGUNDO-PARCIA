from django.contrib import admin
from .models import Video, Usuario

class VideoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'descripcion', 'url')

class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'curso')

# Registrar modelos en el admin
admin.site.register(Video, VideoAdmin)
admin.site.register(Usuario, UsuarioAdmin)
