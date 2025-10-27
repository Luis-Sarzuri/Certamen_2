from django.contrib import admin
from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha_hora', 'lugar', 'capacidad', 'plazas_disponibles', 'precio', 'recaudacion')
    list_filter = ('fecha_hora', 'lugar')
    search_fields = ('titulo', 'lugar')
    readonly_fields = ('recaudacion',)

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('evento', 'usuario', 'creado')
    list_filter = ('evento',)
    search_fields = ('usuario__username', 'evento__titulo')
