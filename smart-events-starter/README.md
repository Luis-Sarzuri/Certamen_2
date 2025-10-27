# Smart Events (Django)

Proyecto de referencia para el **Certamen N°2 - Smart Events**.

Cumple con:
- REQ01: Django Framework.
- REQ02: Front End con Bootstrap y templates heredados.
- REQ03: Listado público de eventos (título, fecha/hora, lugar, imagen, valor, plazas disponibles).
- REQ04: Creación de cuenta de usuario.
- REQ05: Gestión de eventos por Staff vía Django Admin.
- REQ06: Inscripción de usuario autenticado con actualización de plazas disponibles.
- REQ07: Listado de inscripciones propias y anulación.
- REQ08: En Admin: ver asistentes, plazas disponibles y dinero recaudado.

## Requisitos
- Python 3.10+
- pip

## Instalación rápida

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Migraciones e inicio
python manage.py migrate
python manage.py createsuperuser  # para entrar a /admin
python manage.py loaddata seed.json  # (opcional) datos de ejemplo
python manage.py runserver
```

- Sitio: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Estructura
- App principal: `events`
- Autenticación: Django auth (login/logout), registro simple con `UserCreationForm`.
- Templates con herencia (`base.html`).
- Bootstrap por CDN.
- Protección CSRF y permisos en vistas.
- Cálculo de plazas disponibles: `capacidad - inscripciones_confirmadas`.
- Recaudación por evento = `precio * inscripciones_confirmadas` (solo informativo en Admin).

## Comandos útiles
```bash
# crear migraciones si editas modelos
python manage.py makemigrations
python manage.py migrate
```

## Licencia
Uso académico.
