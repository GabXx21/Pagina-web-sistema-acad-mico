from django.db import models


class Institucion(models.Model):
    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre de la institución"
    )

    codigo_amie = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Código AMIE"
    )

    regimen = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Régimen"
    )

    direccion = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="Dirección"
    )

    telefono = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="Teléfono"
    )

    correo = models.EmailField(
        blank=True,
        verbose_name="Correo electrónico"
    )

    logo = models.ImageField(
        upload_to="instituciones/logos/",
        blank=True,
        null=True,
        verbose_name="Logo"
    )

    activo = models.BooleanField(
        default=True,
        verbose_name="Activa"
    )

    creado_en = models.DateTimeField(
        auto_now_add=True
    )

    actualizado_en = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "instituciones"
        ordering = ["nombre"]
        verbose_name = "Institución"
        verbose_name_plural = "Instituciones"

    def __str__(self):
        return self.nombre


class AnioLectivo(models.Model):
    institucion = models.ForeignKey(
        Institucion,
        on_delete=models.PROTECT,
        related_name="anios_lectivos",
        verbose_name="Institución",
    )
    nombre = models.CharField(max_length=50, verbose_name="Año lectivo")
    fecha_inicio = models.DateField(verbose_name="Fecha de inicio")
    fecha_fin = models.DateField(verbose_name="Fecha de fin")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "anios_lectivos"
        ordering = ["-fecha_inicio"]
        verbose_name = "Año lectivo"
        verbose_name_plural = "Años lectivos"
        constraints = [
            models.UniqueConstraint(
                fields=["institucion", "nombre"],
                name="uq_anio_lectivo_institucion_nombre",
            )
        ]

    def __str__(self):
        return f"{self.nombre} - {self.institucion.nombre}"

