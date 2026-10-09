from django.urls import path

from .views import (
    gestionar_asignacion,
    portal_docente,
    portal_estudiante,
)


urlpatterns = [
    path(
        "estudiante/",
        portal_estudiante,
        name="portal_estudiante",
    ),

    path(
        "docente/",
        portal_docente,
        name="portal_docente",
    ),

    path(
        "docente/asignacion/<int:asignacion_id>/",
        gestionar_asignacion,
        name="gestionar_asignacion",
    ),
]