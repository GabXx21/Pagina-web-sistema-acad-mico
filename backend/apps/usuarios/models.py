from django.db import models


class Rol(models.Model):
    nombre = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Nombre del rol",
    )
    descripcion = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="Descripción",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "roles"
        ordering = ["nombre"]
        verbose_name = "Rol"
        verbose_name_plural = "Roles"

    def __str__(self):
        return self.nombre

class Permiso(models.Model):
    codigo = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Código",
    )
    nombre = models.CharField(
        max_length=100,
        verbose_name="Nombre",
    )
    descripcion = models.CharField(
        max_length=250,
        blank=True,
        verbose_name="Descripción",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "permisos"
        ordering = ["codigo"]
        verbose_name = "Permiso"
        verbose_name_plural = "Permisos"

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

class RolPermiso(models.Model):
    rol = models.ForeignKey(
        Rol,
        on_delete=models.CASCADE,
        related_name="rol_permisos",
        verbose_name="Rol",
    )
    permiso = models.ForeignKey(
        Permiso,
        on_delete=models.CASCADE,
        related_name="rol_permisos",
        verbose_name="Permiso",
    )

    class Meta:
        db_table = "rol_permisos"
        verbose_name = "Permiso de rol"
        verbose_name_plural = "Permisos de roles"
        constraints = [
            models.UniqueConstraint(
                fields=["rol", "permiso"],
                name="uq_rol_permiso",
            )
        ]

    def __str__(self):
        return f"{self.rol.nombre} - {self.permiso.codigo}"

from django.contrib.auth.models import User


class Usuario(models.Model):
    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="perfil_usuario",
        verbose_name="Cuenta de usuario",
    )
    institucion = models.ForeignKey(
        "instituciones.Institucion",
        on_delete=models.PROTECT,
        related_name="usuarios",
        null=True,
        blank=True,
        verbose_name="Institución",
    )
    rol = models.ForeignKey(
        Rol,
        on_delete=models.PROTECT,
        related_name="usuarios",
        verbose_name="Rol",
    )
    docente = models.OneToOneField(
        "academico.Docente",
        on_delete=models.PROTECT,
        related_name="usuario",
        null=True,
        blank=True,
        verbose_name="Docente",
    )
    estudiante = models.OneToOneField(
        "academico.Estudiante",
        on_delete=models.PROTECT,
        related_name="usuario",
        null=True,
        blank=True,
        verbose_name="Estudiante",
    )
    activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
    )
    ultimo_acceso = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Último acceso",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "usuarios"
        ordering = ["usuario__username"]
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return self.usuario.username