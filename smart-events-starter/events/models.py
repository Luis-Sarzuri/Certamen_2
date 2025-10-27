from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class Event(models.Model):
    titulo = models.CharField(max_length=100)
    fecha_hora = models.DateTimeField()
    lugar = models.CharField(max_length=120)
    imagen = models.ImageField(upload_to='eventos/', blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    capacidad = models.PositiveIntegerField(default=0)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['fecha_hora']

    def __str__(self):
        return self.titulo

    @property
    def plazas_disponibles(self) -> int:
        inscritos = self.registros.count()
        return max(self.capacidad - inscritos, 0)

    @property
    def recaudacion(self):
        return self.registros.count() * self.precio

    def esta_lleno(self) -> bool:
        return self.plazas_disponibles <= 0

class Registration(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inscripciones')
    evento = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registros')
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('usuario', 'evento')
        ordering = ['-creado']

    def __str__(self):
        return f"{self.usuario} -> {self.evento}"
