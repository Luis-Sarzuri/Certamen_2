from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.views.generic import ListView, DetailView
from .models import Event, Registration
from .forms import RegisterForm

class EventListView(ListView):
    model = Event
    template_name = 'events/event_list.html'
    context_object_name = 'eventos'

class EventDetailView(DetailView):
    model = Event
    template_name = 'events/event_detail.html'
    context_object_name = 'evento'

@login_required
def register_event(request, pk):
    evento = get_object_or_404(Event, pk=pk)
    if evento.esta_lleno():
        messages.error(request, 'No quedan cupos disponibles.')
        return redirect('events:detail', pk=pk)
    reg, created = Registration.objects.get_or_create(usuario=request.user, evento=evento)
    if created:
        messages.success(request, 'Inscripción realizada.')
    else:
        messages.info(request, 'Ya estabas inscrito en este evento.')
    return redirect('events:detail', pk=pk)

@login_required
def unregister_event(request, pk):
    evento = get_object_or_404(Event, pk=pk)
    Registration.objects.filter(usuario=request.user, evento=evento).delete()
    messages.success(request, 'Has anulado tu inscripción.')
    return redirect('events:detail', pk=pk)

@login_required
def my_registrations(request):
    registros = Registration.objects.filter(usuario=request.user).select_related('evento')
    return render(request, 'events/my_registrations.html', {'registros': registros})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cuenta creada, ya puedes iniciar sesión.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})
