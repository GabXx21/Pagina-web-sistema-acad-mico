from django.contrib import admin
from .models import Rol, Permiso, RolPermiso, Usuario


@admin.register(Rol)
class RolAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion", "activo")
    search_fields = ("nombre", "descripcion")
    list_filter = ("activo",)


@admin.register(Permiso)
class PermisoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre", "descripcion", "activo")
    search_fields = ("codigo", "nombre", "descripcion")
    list_filter = ("activo",)


@admin.register(RolPermiso)
class RolPermisoAdmin(admin.ModelAdmin):
    list_display = ("rol", "permiso")
    search_fields = (
        "rol__nombre",
        "permiso__codigo",
        "permiso__nombre",
    )
    list_filter = ("rol", "permiso")


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = (
        "usuario",
        "institucion",
        "rol",
        "docente",
        "estudiante",
        "activo",
        "ultimo_acceso",
    )
    search_fields = (
        "usuario__username",
        "usuario__first_name",
        "usuario__last_name",
        "usuario__email",
        "docente__nombres",
        "docente__apellidos",
        "docente__cedula",
        "estudiante__nombres",
        "estudiante__apellidos",
        "estudiante__cedula",
    )
    list_filter = (
        "rol",
        "institucion",
        "activo",
    )
    autocomplete_fields = (
        "usuario",
        "institucion",
        "rol",
        "docente",
        "estudiante",
    )