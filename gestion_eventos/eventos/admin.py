from django.contrib import admin
from .models import Usuario, Evento, RegistroEvento


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email')
    search_fields = ('nombre', 'email')


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha', 'organizador')
    list_filter = ('fecha', 'organizador')
    search_fields = ('titulo', 'descripcion')


@admin.register(RegistroEvento)
class RegistroEventoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'evento', 'fecha_registro')
    list_filter = ('fecha_registro', 'evento')
    search_fields = ('usuario__nombre', 'evento__titulo')
