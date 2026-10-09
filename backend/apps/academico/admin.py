from django.contrib import admin
from .models import (
    Docente,
    Estudiante,
    Curso,
    Matricula,
    Asignatura,
    AsignacionDocente,
    Trimestre,
    Actividad,
    ConfiguracionCalificaciones,
    Calificacion,
    Asistencia,
    Feriado,
    Justificacion,
    Alerta,
    Refuerzo,
    RefuerzoActividad,
    HistorialAcademico,
    ImportacionHistorica,
    ImportacionHistoricaDetalle,
)


@admin.register(Docente)
class DocenteAdmin(admin.ModelAdmin):
    list_display = (
        "apellidos",
        "nombres",
        "cedula",
        "correo_institucional",
        "activo",
    )
    search_fields = (
        "apellidos",
        "nombres",
        "cedula",
        "correo_institucional",
    )
    list_filter = ("activo",)


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = (
        "apellidos",
        "nombres",
        "cedula",
        "sexo",
        "nee",
        "activo",
    )
    search_fields = (
        "apellidos",
        "nombres",
        "cedula",
    )
    list_filter = (
        "sexo",
        "nee",
        "activo",
    )


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = (
        "nivel",
        "grado",
        "paralelo",
        "jornada",
        "anio_lectivo",
        "tutor",
        "activo",
    )
    search_fields = (
        "nivel",
        "grado",
        "paralelo",
        "anio_lectivo__nombre",
    )
    list_filter = (
        "nivel",
        "anio_lectivo",
        "activo",
    )


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = (
        "estudiante",
        "curso",
        "fecha_matricula",
        "fecha_fin",
        "estado",
    )
    search_fields = (
        "estudiante__apellidos",
        "estudiante__nombres",
        "estudiante__cedula",
        "curso__grado",
        "curso__paralelo",
    )
    list_filter = (
        "estado",
        "curso__anio_lectivo",
    )


@admin.register(Asignatura)
class AsignaturaAdmin(admin.ModelAdmin):
    list_display = (
        "codigo",
        "nombre",
        "area",
        "horas_semanales",
        "activo",
    )
    search_fields = (
        "codigo",
        "nombre",
        "area",
    )
    list_filter = (
        "area",
        "activo",
    )


@admin.register(AsignacionDocente)
class AsignacionDocenteAdmin(admin.ModelAdmin):
    list_display = (
        "docente",
        "asignatura",
        "curso",
        "anio_lectivo",
        "activo",
    )
    search_fields = (
        "docente__apellidos",
        "docente__nombres",
        "asignatura__nombre",
        "curso__grado",
        "curso__paralelo",
    )
    list_filter = (
        "anio_lectivo",
        "activo",
    )


@admin.register(Trimestre)
class TrimestreAdmin(admin.ModelAdmin):
    list_display = (
        "numero",
        "nombre",
        "anio_lectivo",
        "fecha_inicio",
        "fecha_fin",
        "activo",
    )
    search_fields = (
        "nombre",
        "anio_lectivo__nombre",
    )
    list_filter = (
        "anio_lectivo",
        "activo",
    )


@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "tipo",
        "asignacion_docente",
        "trimestre",
        "fecha",
        "ponderacion",
        "estado",
    )
    search_fields = (
        "nombre",
        "asignacion_docente__asignatura__nombre",
        "asignacion_docente__docente__apellidos",
    )
    list_filter = (
        "tipo",
        "estado",
        "trimestre",
    )


@admin.register(ConfiguracionCalificaciones)
class ConfiguracionCalificacionesAdmin(admin.ModelAdmin):
    list_display = (
        "anio_lectivo",
        "tipo_actividad",
        "porcentaje",
        "activo",
    )
    list_filter = (
        "anio_lectivo",
        "tipo_actividad",
        "activo",
    )


@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = (
        "estudiante",
        "actividad",
        "nota",
        "estado",
        "registrado_por",
        "actualizado_en",
    )
    search_fields = (
        "estudiante__apellidos",
        "estudiante__nombres",
        "estudiante__cedula",
        "actividad__nombre",
    )
    list_filter = (
        "estado",
        "actividad__trimestre",
    )


@admin.register(Asistencia)
class AsistenciaAdmin(admin.ModelAdmin):
    list_display = (
        "matricula",
        "fecha",
        "estado",
        "registrado_por",
    )
    search_fields = (
        "matricula__estudiante__apellidos",
        "matricula__estudiante__nombres",
        "matricula__estudiante__cedula",
    )
    list_filter = (
        "estado",
        "fecha",
    )


@admin.register(Feriado)
class FeriadoAdmin(admin.ModelAdmin):
    list_display = (
        "fecha",
        "descripcion",
        "anio_lectivo",
        "activo",
    )
    search_fields = (
        "descripcion",
        "anio_lectivo__nombre",
    )
    list_filter = (
        "anio_lectivo",
        "activo",
    )


@admin.register(Justificacion)
class JustificacionAdmin(admin.ModelAdmin):
    list_display = (
        "asistencia",
        "estado",
        "aprobado_por",
        "fecha_aprobacion",
        "creado_en",
    )
    search_fields = (
        "asistencia__matricula__estudiante__apellidos",
        "asistencia__matricula__estudiante__nombres",
        "motivo",
    )
    list_filter = (
        "estado",
        "fecha_aprobacion",
    )


@admin.register(Alerta)
class AlertaAdmin(admin.ModelAdmin):
    list_display = (
        "estudiante",
        "anio_lectivo",
        "tipo",
        "fecha",
        "estado",
    )
    search_fields = (
        "estudiante__apellidos",
        "estudiante__nombres",
        "estudiante__cedula",
        "descripcion",
    )
    list_filter = (
        "tipo",
        "estado",
        "anio_lectivo",
    )


@admin.register(Refuerzo)
class RefuerzoAdmin(admin.ModelAdmin):
    list_display = (
        "estudiante",
        "asignatura",
        "docente",
        "trimestre",
        "fecha_inicio",
        "fecha_fin",
        "estado",
    )
    search_fields = (
        "estudiante__apellidos",
        "estudiante__nombres",
        "estudiante__cedula",
        "asignatura__nombre",
        "docente__apellidos",
    )
    list_filter = (
        "estado",
        "trimestre",
        "anio_lectivo",
    )


@admin.register(RefuerzoActividad)
class RefuerzoActividadAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "refuerzo",
        "fecha",
        "resultado",
    )
    search_fields = (
        "nombre",
        "refuerzo__estudiante__apellidos",
        "refuerzo__estudiante__nombres",
    )
    list_filter = ("fecha",)


@admin.register(HistorialAcademico)
class HistorialAcademicoAdmin(admin.ModelAdmin):
    list_display = (
        "estudiante",
        "anio_lectivo",
        "institucion_origen",
        "nivel",
        "curso",
        "asignatura",
        "periodo",
        "nota_original",
        "nota_normalizada",
        "escala",
        "fuente",
    )
    search_fields = (
        "estudiante__apellidos",
        "estudiante__nombres",
        "estudiante__cedula",
        "asignatura",
        "curso",
        "anio_lectivo__nombre",
        "institucion_origen__nombre",
    )
    list_filter = (
        "escala",
        "fuente",
        "anio_lectivo",
        "institucion_origen",
    )


@admin.register(ImportacionHistorica)
class ImportacionHistoricaAdmin(admin.ModelAdmin):
    list_display = (
        "nombre_archivo",
        "institucion",
        "anio_lectivo",
        "tipo_archivo",
        "estado",
        "registros_detectados",
        "registros_validos",
        "registros_ambiguos",
        "registros_importados",
        "realizado_por",
        "creado_en",
    )
    search_fields = (
        "nombre_archivo",
        "institucion__nombre",
        "anio_lectivo__nombre",
        "realizado_por__usuario__username",
    )
    list_filter = (
        "tipo_archivo",
        "estado",
        "institucion",
        "anio_lectivo",
    )


@admin.register(ImportacionHistoricaDetalle)
class ImportacionHistoricaDetalleAdmin(admin.ModelAdmin):
    list_display = (
        "importacion",
        "nombres_originales",
        "apellidos_originales",
        "cedula_original",
        "estudiante",
        "asignatura",
        "nota_original",
        "confianza_coincidencia",
        "estado",
    )
    search_fields = (
        "nombres_originales",
        "apellidos_originales",
        "cedula_original",
        "estudiante__apellidos",
        "estudiante__nombres",
        "estudiante__cedula",
        "asignatura",
    )
    list_filter = (
        "estado",
        "escala",
        "importacion",
    )