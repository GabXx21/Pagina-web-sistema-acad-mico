from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import AsignacionDocente

from .models import AsignacionDocente


@login_required
def portal_estudiante(request):
    usuario = getattr(request.user, "perfil_usuario", None)

    if usuario is None or usuario.rol.nombre != "Estudiante":
        return render(
            request,
            "academico/acceso_denegado.html",
            status=403,
        )

    estudiante = usuario.estudiante

    if estudiante is None:
        return render(
            request,
            "academico/acceso_denegado.html",
            status=403,
        )

    matriculas = (
        estudiante.matriculas
        .select_related(
            "curso",
            "curso__anio_lectivo",
        )
        .order_by("-curso__anio_lectivo__fecha_inicio")
    )

    calificaciones = (
        estudiante.calificaciones
        .filter(estado="PUBLICADA")
        .select_related(
            "actividad",
            "actividad__asignacion_docente",
            "actividad__asignacion_docente__asignatura",
            "actividad__trimestre",
        )
        .order_by(
            "actividad__trimestre__numero",
            "actividad__fecha",
        )
    )

    contexto = {
        "estudiante": estudiante,
        "matriculas": matriculas,
        "calificaciones": calificaciones,
    }

    return render(
        request,
        "academico/portal_estudiante.html",
        contexto,
    )

@login_required
def portal_docente(request):
    usuario = getattr(request.user, "perfil_usuario", None)

    if usuario is None or usuario.rol.nombre != "Docente":
        return render(
            request,
            "academico/acceso_denegado.html",
            status=403,
        )

    docente = usuario.docente

    if docente is None:
        return render(
            request,
            "academico/acceso_denegado.html",
            status=403,
        )

    asignaciones = (
        AsignacionDocente.objects
        .filter(
            docente=docente,
            activo=True,
        )
        .select_related(
            "curso",
            "curso__anio_lectivo",
            "asignatura",
        )
        .order_by(
            "-curso__anio_lectivo__fecha_inicio",
            "curso__nivel",
            "curso__grado",
            "curso__paralelo",
            "asignatura__nombre",
        )
    )

    contexto = {
        "docente": docente,
        "asignaciones": asignaciones,
    }

    return render(
        request,
        "academico/portal_docente.html",
        contexto,
    )

@login_required
def gestionar_asignacion(request, asignacion_id):
    usuario = getattr(request.user, "perfil_usuario", None)

    if usuario is None or usuario.rol.nombre != "Docente":
        return render(
            request,
            "academico/acceso_denegado.html",
            status=403,
        )

    docente = usuario.docente

    if docente is None:
        return render(
            request,
            "academico/acceso_denegado.html",
            status=403,
        )

    asignacion = get_object_or_404(
        AsignacionDocente.objects.select_related(
            "curso",
            "curso__anio_lectivo",
            "asignatura",
            "docente",
        ),
        id=asignacion_id,
        docente=docente,
        activo=True,
    )

    contexto = {
        "docente": docente,
        "asignacion": asignacion,
    }

    return render(
        request,
        "academico/gestionar_asignacion.html",
        contexto,
    )