from django.urls import path
from .views import EventListView, EventDetailView, register_event, unregister_event, my_registrations

app_name = 'events'

urlpatterns = [
    path('', EventListView.as_view(), name='list'),
    path('evento/<int:pk>/', EventDetailView.as_view(), name='detail'),
    path('evento/<int:pk>/inscribirme/', register_event, name='register'),
    path('evento/<int:pk>/anular/', unregister_event, name='unregister'),
    path('mis-inscripciones/', my_registrations, name='my_regs'),
]
