from django.contrib import admin
from .models import Institucion, AnioLectivo


@admin.register(Institucion)
class InstitucionAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "codigo_amie",
        "regimen",
        "telefono",
        "correo",
        "activo",
    )
    search_fields = (
        "nombre",
        "codigo_amie",
    )
    list_filter = (
        "regimen",
        "activo",
    )


@admin.register(AnioLectivo)
class AnioLectivoAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "institucion",
        "fecha_inicio",
        "fecha_fin",
        "activo",
    )
    search_fields = (
        "nombre",
        "institucion__nombre",
    )
    list_filter = (
        "activo",
        "institucion",
    )
    ordering = (
        "-fecha_inicio",
    )
