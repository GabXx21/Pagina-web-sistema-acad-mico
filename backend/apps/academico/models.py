from django.db import models


class Docente(models.Model):
    cedula = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Cédula",
    )
    nombres = models.CharField(
        max_length=100,
        verbose_name="Nombres",
    )
    apellidos = models.CharField(
        max_length=100,
        verbose_name="Apellidos",
    )
    correo_institucional = models.EmailField(
        blank=True,
        verbose_name="Correo institucional",
    )
    correo_personal = models.EmailField(
        blank=True,
        verbose_name="Correo personal",
    )
    telefono = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="Teléfono",
    )
    whatsapp = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="WhatsApp",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "docentes"
        ordering = ["apellidos", "nombres"]
        verbose_name = "Docente"
        verbose_name_plural = "Docentes"

    def __str__(self):
        return f"{self.apellidos} {self.nombres}"


class Estudiante(models.Model):
    cedula = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        verbose_name="Cédula",
    )
    nombres = models.CharField(
        max_length=100,
        verbose_name="Nombres",
    )
    apellidos = models.CharField(
        max_length=100,
        verbose_name="Apellidos",
    )
    sexo = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Sexo",
    )
    nee = models.BooleanField(
        default=False,
        verbose_name="Necesidad educativa especial",
    )
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "estudiantes"
        ordering = ["apellidos", "nombres"]
        verbose_name = "Estudiante"
        verbose_name_plural = "Estudiantes"

    def __str__(self):
        return f"{self.apellidos} {self.nombres}"

class Curso(models.Model):
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="cursos",
        verbose_name="Año lectivo",
    )
    nivel = models.CharField(
        max_length=50,
        verbose_name="Nivel",
    )
    grado = models.CharField(
        max_length=50,
        verbose_name="Grado",
    )
    paralelo = models.CharField(
        max_length=10,
        verbose_name="Paralelo",
    )
    jornada = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="Jornada",
    )
    tutor = models.ForeignKey(
        Docente,
        on_delete=models.PROTECT,
        related_name="cursos_tutor",
        null=True,
        blank=True,
        verbose_name="Tutor",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "cursos"
        ordering = ["anio_lectivo", "nivel", "grado", "paralelo"]
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "anio_lectivo",
                    "nivel",
                    "grado",
                    "paralelo",
                ],
                name="uq_curso_anio_nivel_grado_paralelo",
            )
        ]

    def __str__(self):
        return f"{self.nivel} - {self.grado} {self.paralelo}"

class Matricula(models.Model):
    ESTADOS = [
        ("ACTIVA", "Activa"),
        ("RETIRADO", "Retirado"),
        ("TRASLADADO", "Trasladado"),
        ("FINALIZADA", "Finalizada"),
    ]

    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.PROTECT,
        related_name="matriculas",
        verbose_name="Estudiante",
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.PROTECT,
        related_name="matriculas",
        verbose_name="Curso",
    )
    fecha_matricula = models.DateField(
        verbose_name="Fecha de matrícula",
    )
    fecha_fin = models.DateField(
        null=True,
        blank=True,
        verbose_name="Fecha de finalización",
    )
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default="ACTIVA",
        verbose_name="Estado",
    )
    motivo_movimiento = models.TextField(
        blank=True,
        verbose_name="Motivo del movimiento",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "matriculas"
        ordering = ["-fecha_matricula"]
        verbose_name = "Matrícula"
        verbose_name_plural = "Matrículas"

    def __str__(self):
        return (
            f"{self.estudiante} - "
            f"{self.curso} - "
            f"{self.estado}"
        )

class Asignatura(models.Model):
    codigo = models.CharField(
        max_length=30,
        unique=True,
        verbose_name="Código",
    )
    nombre = models.CharField(
        max_length=150,
        verbose_name="Nombre",
    )
    area = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Área",
    )
    horas_semanales = models.PositiveIntegerField(
        default=0,
        verbose_name="Horas semanales",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "asignaturas"
        ordering = ["nombre"]
        verbose_name = "Asignatura"
        verbose_name_plural = "Asignaturas"

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class AsignacionDocente(models.Model):
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="asignaciones_docentes",
        verbose_name="Año lectivo",
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.PROTECT,
        related_name="asignaciones_docentes",
        verbose_name="Curso",
    )
    asignatura = models.ForeignKey(
        Asignatura,
        on_delete=models.PROTECT,
        related_name="asignaciones_docentes",
        verbose_name="Asignatura",
    )
    docente = models.ForeignKey(
        Docente,
        on_delete=models.PROTECT,
        related_name="asignaciones_docentes",
        verbose_name="Docente",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "asignaciones_docentes"
        ordering = ["anio_lectivo", "curso", "asignatura"]
        verbose_name = "Asignación docente"
        verbose_name_plural = "Asignaciones docentes"
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "anio_lectivo",
                    "curso",
                    "asignatura",
                ],
                name="uq_asignacion_anio_curso_asignatura",
            )
        ]

    def __str__(self):
        return (
            f"{self.docente} - "
            f"{self.asignatura.nombre} - "
            f"{self.curso}"
        )


class Trimestre(models.Model):
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="trimestres",
        verbose_name="Año lectivo",
    )
    numero = models.SmallIntegerField(
    verbose_name="Número",
    )
    nombre = models.CharField(
        max_length=50,
        verbose_name="Nombre",
    )
    fecha_inicio = models.DateField(
        verbose_name="Fecha de inicio",
    )
    fecha_fin = models.DateField(
        verbose_name="Fecha de fin",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "trimestres"
        ordering = ["anio_lectivo", "numero"]
        verbose_name = "Trimestre"
        verbose_name_plural = "Trimestres"
        constraints = [
            models.UniqueConstraint(
                fields=["anio_lectivo", "numero"],
                name="uq_trimestre_anio_numero",
            ),
            models.CheckConstraint(
                condition=models.Q(numero__gte=1, numero__lte=3),
                name="ck_trimestre_numero_1_3",
            ),
        ]

    def __str__(self):
        return f"{self.nombre} - {self.anio_lectivo.nombre}"

class Actividad(models.Model):
    TIPOS = [
        ("TAREA", "Tarea"),
        ("ACTIVIDAD_INDIVIDUAL", "Actividad individual"),
        ("ACTIVIDAD_GRUPAL", "Actividad grupal"),
        ("LECCION", "Lección"),
        ("PRUEBA", "Prueba"),
    ]

    ESTADOS = [
        ("BORRADOR", "Borrador"),
        ("PUBLICADA", "Publicada"),
        ("BLOQUEADA", "Bloqueada"),
    ]

    asignacion_docente = models.ForeignKey(
        AsignacionDocente,
        on_delete=models.PROTECT,
        related_name="actividades",
        verbose_name="Asignación docente",
    )
    trimestre = models.ForeignKey(
        Trimestre,
        on_delete=models.PROTECT,
        related_name="actividades",
        verbose_name="Trimestre",
    )
    tipo = models.CharField(
        max_length=30,
        choices=TIPOS,
        verbose_name="Tipo",
    )
    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre",
    )
    descripcion = models.TextField(
        blank=True,
        verbose_name="Descripción",
    )
    fecha = models.DateField(
        verbose_name="Fecha",
    )
    ponderacion = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Ponderación (%)",
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default="BORRADOR",
        verbose_name="Estado",
    )
    creado_por = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.PROTECT,
        related_name="actividades_creadas",
        verbose_name="Creado por",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "actividades"
        ordering = ["trimestre", "fecha", "nombre"]
        verbose_name = "Actividad"
        verbose_name_plural = "Actividades"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(ponderacion__gte=0)
                & models.Q(ponderacion__lte=100),
                name="ck_actividad_ponderacion_0_100",
            )
        ]

    def __str__(self):
        return f"{self.nombre} - {self.asignacion_docente.asignatura.nombre}"

class ConfiguracionCalificaciones(models.Model):
    TIPOS = [
        ("TAREA", "Tarea"),
        ("ACTIVIDAD_INDIVIDUAL", "Actividad individual"),
        ("ACTIVIDAD_GRUPAL", "Actividad grupal"),
        ("LECCION", "Lección"),
        ("PRUEBA", "Prueba"),
    ]

    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="configuraciones_calificaciones",
        verbose_name="Año lectivo",
    )
    tipo_actividad = models.CharField(
        max_length=30,
        choices=TIPOS,
        verbose_name="Tipo de actividad",
    )
    porcentaje = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Porcentaje",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "configuracion_calificaciones"
        ordering = ["anio_lectivo", "tipo_actividad"]
        verbose_name = "Configuración de calificaciones"
        verbose_name_plural = "Configuraciones de calificaciones"
        constraints = [
            models.UniqueConstraint(
                fields=["anio_lectivo", "tipo_actividad"],
                name="uq_config_calificacion_anio_tipo",
            ),
            models.CheckConstraint(
                condition=models.Q(porcentaje__gte=0)
                & models.Q(porcentaje__lte=100),
                name="ck_config_calificacion_porcentaje_0_100",
            ),
        ]

    def __str__(self):
        return (
            f"{self.anio_lectivo.nombre} - "
            f"{self.tipo_actividad}: {self.porcentaje}%"
        )

class Calificacion(models.Model):
    ESTADOS = [
        ("BORRADOR", "Borrador"),
        ("PUBLICADA", "Publicada"),
        ("BLOQUEADA", "Bloqueada"),
    ]

    actividad = models.ForeignKey(
        Actividad,
        on_delete=models.PROTECT,
        related_name="calificaciones",
        verbose_name="Actividad",
    )
    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.PROTECT,
        related_name="calificaciones",
        verbose_name="Estudiante",
    )
    nota = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Nota",
    )
    observacion = models.TextField(
        blank=True,
        verbose_name="Observación",
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default="BORRADOR",
        verbose_name="Estado",
    )
    registrado_por = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.PROTECT,
        related_name="calificaciones_registradas",
        verbose_name="Registrado por",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "calificaciones"
        ordering = ["actividad", "estudiante"]
        verbose_name = "Calificación"
        verbose_name_plural = "Calificaciones"
        constraints = [
            models.UniqueConstraint(
                fields=["actividad", "estudiante"],
                name="uq_calificacion_actividad_estudiante",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(nota__isnull=True)
                    | (
                        models.Q(nota__gte=0)
                        & models.Q(nota__lte=10)
                    )
                ),
                name="ck_calificacion_nota_0_10",
            ),
        ]

    def __str__(self):
        return (
            f"{self.estudiante} - "
            f"{self.actividad.nombre} - "
            f"{self.nota}"
        )

class Asistencia(models.Model):
    ESTADOS = [
        ("PRESENTE", "Presente"),
        ("FALTA_JUSTIFICADA", "Falta justificada"),
        ("FALTA_INJUSTIFICADA", "Falta injustificada"),
        ("ATRASO", "Atraso"),
        ("NO_REGISTRADA", "No registrada"),
    ]

    matricula = models.ForeignKey(
        Matricula,
        on_delete=models.PROTECT,
        related_name="asistencias",
        verbose_name="Matrícula",
    )
    fecha = models.DateField(
        verbose_name="Fecha",
    )
    estado = models.CharField(
        max_length=25,
        choices=ESTADOS,
        verbose_name="Estado",
    )
    observacion = models.TextField(
        blank=True,
        verbose_name="Observación",
    )
    registrado_por = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.PROTECT,
        related_name="asistencias_registradas",
        verbose_name="Registrado por",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "asistencias"
        ordering = ["-fecha", "matricula"]
        verbose_name = "Asistencia"
        verbose_name_plural = "Asistencias"
        constraints = [
            models.UniqueConstraint(
                fields=["matricula", "fecha"],
                name="uq_asistencia_matricula_fecha",
            )
        ]

    def __str__(self):
        return (
            f"{self.matricula.estudiante} - "
            f"{self.fecha} - {self.estado}"
        )

class Feriado(models.Model):
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="feriados",
        verbose_name="Año lectivo",
    )
    fecha = models.DateField(
        verbose_name="Fecha",
    )
    descripcion = models.CharField(
        max_length=200,
        verbose_name="Descripción",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "feriados"
        ordering = ["fecha"]
        verbose_name = "Feriado"
        verbose_name_plural = "Feriados"
        constraints = [
            models.UniqueConstraint(
                fields=["anio_lectivo", "fecha"],
                name="uq_feriado_anio_fecha",
            )
        ]

    def __str__(self):
        return f"{self.fecha} - {self.descripcion}"


class Justificacion(models.Model):
    ESTADOS = [
        ("PENDIENTE", "Pendiente"),
        ("APROBADA", "Aprobada"),
        ("RECHAZADA", "Rechazada"),
    ]

    asistencia = models.OneToOneField(
        Asistencia,
        on_delete=models.PROTECT,
        related_name="justificacion",
        verbose_name="Asistencia",
    )
    motivo = models.TextField(
        verbose_name="Motivo",
    )
    documento = models.FileField(
        upload_to="justificaciones/",
        blank=True,
        null=True,
        verbose_name="Documento de respaldo",
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default="PENDIENTE",
        verbose_name="Estado",
    )
    aprobado_por = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.PROTECT,
        related_name="justificaciones_aprobadas",
        null=True,
        blank=True,
        verbose_name="Aprobado por",
    )
    fecha_aprobacion = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Fecha de aprobación",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "justificaciones"
        ordering = ["-creado_en"]
        verbose_name = "Justificación"
        verbose_name_plural = "Justificaciones"

    def __str__(self):
        return (
            f"{self.asistencia.matricula.estudiante} - "
            f"{self.asistencia.fecha}"
        )

class Alerta(models.Model):
    TIPOS = [
        ("BAJO_DESEMPENO", "Bajo desempeño académico"),
        ("INASISTENCIA_1", "Alerta por inasistencia 1"),
        ("INASISTENCIA_2", "Alerta por inasistencia 2"),
        ("INASISTENCIA_3", "Alerta por inasistencia 3"),
        ("OTRA", "Otra"),
    ]

    ESTADOS = [
        ("ACTIVA", "Activa"),
        ("ATENDIDA", "Atendida"),
        ("CERRADA", "Cerrada"),
    ]

    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.PROTECT,
        related_name="alertas",
        verbose_name="Estudiante",
    )
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="alertas",
        verbose_name="Año lectivo",
    )
    tipo = models.CharField(
        max_length=30,
        choices=TIPOS,
        verbose_name="Tipo",
    )
    descripcion = models.TextField(
        verbose_name="Descripción",
    )
    fecha = models.DateField(
        verbose_name="Fecha",
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default="ACTIVA",
        verbose_name="Estado",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "alertas"
        ordering = ["-fecha"]
        verbose_name = "Alerta"
        verbose_name_plural = "Alertas"

    def __str__(self):
        return f"{self.estudiante} - {self.get_tipo_display()}"

class Refuerzo(models.Model):
    ESTADOS = [
        ("PLANIFICADO", "Planificado"),
        ("EN_PROCESO", "En proceso"),
        ("COMPLETADO", "Completado"),
        ("CANCELADO", "Cancelado"),
    ]

    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.PROTECT,
        related_name="refuerzos",
        verbose_name="Estudiante",
    )
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="refuerzos",
        verbose_name="Año lectivo",
    )
    asignatura = models.ForeignKey(
        Asignatura,
        on_delete=models.PROTECT,
        related_name="refuerzos",
        verbose_name="Asignatura",
    )
    docente = models.ForeignKey(
        Docente,
        on_delete=models.PROTECT,
        related_name="refuerzos",
        verbose_name="Docente responsable",
    )
    trimestre = models.ForeignKey(
        Trimestre,
        on_delete=models.PROTECT,
        related_name="refuerzos",
        verbose_name="Trimestre",
    )
    alerta = models.ForeignKey(
        Alerta,
        on_delete=models.PROTECT,
        related_name="refuerzos",
        null=True,
        blank=True,
        verbose_name="Alerta relacionada",
    )
    motivo = models.TextField(verbose_name="Motivo del refuerzo")
    fecha_inicio = models.DateField(verbose_name="Fecha de inicio")
    fecha_fin = models.DateField(
        null=True,
        blank=True,
        verbose_name="Fecha de finalización",
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default="PLANIFICADO",
        verbose_name="Estado",
    )
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "refuerzos"
        ordering = ["-fecha_inicio"]
        verbose_name = "Refuerzo académico"
        verbose_name_plural = "Refuerzos académicos"

    def __str__(self):
        return f"{self.estudiante} - {self.asignatura.nombre} - {self.trimestre.nombre}"

class RefuerzoActividad(models.Model):
    refuerzo = models.ForeignKey(
        Refuerzo,
        on_delete=models.PROTECT,
        related_name="actividades_refuerzo",
        verbose_name="Refuerzo",
    )
    nombre = models.CharField(
        max_length=200,
        verbose_name="Actividad",
    )
    descripcion = models.TextField(
        blank=True,
        verbose_name="Descripción",
    )
    fecha = models.DateField(
        verbose_name="Fecha",
    )
    resultado = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Resultado",
    )
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "refuerzo_actividades"
        ordering = ["fecha", "nombre"]
        verbose_name = "Actividad de refuerzo"
        verbose_name_plural = "Actividades de refuerzo"

    def __str__(self):
        return f"{self.refuerzo.estudiante} - {self.nombre}"

class HistorialAcademico(models.Model):
    ESCALAS = [
        ("0_10", "0 a 10"),
        ("0_100", "0 a 100"),
        ("LETRAS", "Letras"),
        ("CUALITATIVA", "Cualitativa"),
        ("APROBADO_REPROBADO", "Aprobado / Reprobado"),
        ("OTRA", "Otra"),
    ]

    FUENTES = [
        ("EXCEL", "Excel"),
        ("PDF", "PDF"),
        ("OCR", "OCR"),
        ("MANUAL", "Registro manual"),
    ]

    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.PROTECT,
        related_name="historial_academico",
        verbose_name="Estudiante",
    )
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="historial_academico",
        verbose_name="Año lectivo",
    )
    institucion_origen = models.ForeignKey(
        "instituciones.Institucion",
        on_delete=models.PROTECT,
        related_name="historial_academico_origen",
        verbose_name="Institución de origen",
    )
    nivel = models.CharField(
        max_length=100,
        verbose_name="Nivel",
    )
    curso = models.CharField(
        max_length=100,
        verbose_name="Curso",
    )
    asignatura = models.CharField(
        max_length=150,
        verbose_name="Asignatura",
    )
    periodo = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Periodo",
    )
    nota_original = models.CharField(
        max_length=100,
        verbose_name="Nota original",
    )
    nota_normalizada = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Nota normalizada",
    )
    escala = models.CharField(
        max_length=30,
        choices=ESCALAS,
        default="0_10",
        verbose_name="Escala",
    )
    fuente = models.CharField(
        max_length=15,
        choices=FUENTES,
        default="MANUAL",
        verbose_name="Fuente",
    )
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "historial_academico"
        ordering = ["-anio_lectivo", "nivel", "curso", "asignatura"]
        verbose_name = "Historial académico"
        verbose_name_plural = "Historial académico"

    def __str__(self):
        return f"{self.estudiante} - {self.anio_lectivo.nombre} - {self.asignatura}"

class ImportacionHistorica(models.Model):
    ESTADOS = [
        ("CARGADA", "Archivo cargado"),
        ("PROCESANDO", "Procesando"),
        ("REVISION", "Pendiente de revisión"),
        ("CONFIRMADA", "Confirmada"),
        ("RECHAZADA", "Rechazada"),
        ("ERROR", "Error"),
    ]

    TIPOS_ARCHIVO = [
        ("EXCEL", "Excel"),
        ("PDF", "PDF"),
        ("OCR", "OCR"),
    ]

    institucion = models.ForeignKey(
        "instituciones.Institucion",
        on_delete=models.PROTECT,
        related_name="importaciones_historicas",
        verbose_name="Institución",
    )
    anio_lectivo = models.ForeignKey(
        "instituciones.AnioLectivo",
        on_delete=models.PROTECT,
        related_name="importaciones_historicas",
        verbose_name="Año lectivo",
    )
    realizado_por = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.PROTECT,
        related_name="importaciones_historicas",
        verbose_name="Realizado por",
    )
    archivo = models.FileField(
        upload_to="importaciones/historicas/",
        verbose_name="Archivo",
    )
    tipo_archivo = models.CharField(
        max_length=10,
        choices=TIPOS_ARCHIVO,
        verbose_name="Tipo de archivo",
    )
    nombre_archivo = models.CharField(
        max_length=255,
        verbose_name="Nombre del archivo",
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default="CARGADA",
        verbose_name="Estado",
    )
    registros_detectados = models.PositiveIntegerField(
        default=0,
        verbose_name="Registros detectados",
    )
    registros_validos = models.PositiveIntegerField(
        default=0,
        verbose_name="Registros válidos",
    )
    registros_ambiguos = models.PositiveIntegerField(
        default=0,
        verbose_name="Registros ambiguos",
    )
    registros_importados = models.PositiveIntegerField(
        default=0,
        verbose_name="Registros importados",
    )
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "importaciones_historicas"
        ordering = ["-creado_en"]
        verbose_name = "Importación histórica"
        verbose_name_plural = "Importaciones históricas"

    def __str__(self):
        return f"{self.nombre_archivo} - {self.estado}"

class ImportacionHistoricaDetalle(models.Model):
    ESTADOS = [
        ("PENDIENTE", "Pendiente"),
        ("VALIDO", "Válido"),
        ("AMBIGUO", "Ambiguo"),
        ("RECHAZADO", "Rechazado"),
        ("IMPORTADO", "Importado"),
    ]

    importacion = models.ForeignKey(
        ImportacionHistorica,
        on_delete=models.PROTECT,
        related_name="detalles",
        verbose_name="Importación",
    )
    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.PROTECT,
        related_name="detalles_importaciones_historicas",
        null=True,
        blank=True,
        verbose_name="Estudiante coincidente",
    )
    cedula_original = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="Cédula original",
    )
    nombres_originales = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Nombres originales",
    )
    apellidos_originales = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Apellidos originales",
    )
    nivel = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Nivel",
    )
    curso = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Curso",
    )
    asignatura = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Asignatura",
    )
    periodo = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Periodo",
    )
    nota_original = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Nota original",
    )
    nota_normalizada = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Nota normalizada",
    )
    escala = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="Escala",
    )
    confianza_coincidencia = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Confianza de coincidencia (%)",
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default="PENDIENTE",
        verbose_name="Estado",
    )
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "importaciones_historicas_detalle"
        ordering = ["id"]
        verbose_name = "Detalle de importación histórica"
        verbose_name_plural = "Detalles de importaciones históricas"

    def __str__(self):
        return f"{self.nombres_originales} {self.apellidos_originales} - {self.asignatura}"

