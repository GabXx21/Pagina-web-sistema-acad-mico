from django.db import models


class Auditoria(models.Model):
    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.PROTECT,
        related_name="auditorias",
        null=True,
        blank=True,
        verbose_name="Usuario",
    )
    fecha_hora = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha y hora",
    )
    modulo = models.CharField(
        max_length=100,
        verbose_name="Módulo",
    )
    accion = models.CharField(
        max_length=100,
        verbose_name="Acción",
    )
    modelo = models.CharField(
        max_length=100,
        verbose_name="Modelo",
    )
    registro_id = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="ID del registro",
    )
    valores_anteriores = models.JSONField(
        null=True,
        blank=True,
        verbose_name="Valores anteriores",
    )
    valores_nuevos = models.JSONField(
        null=True,
        blank=True,
        verbose_name="Valores nuevos",
    )
    ip = models.GenericIPAddressField(
        null=True,
        blank=True,
        verbose_name="Dirección IP",
    )
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
    )

    class Meta:
        db_table = "auditorias"
        ordering = ["-fecha_hora"]
        verbose_name = "Auditoría"
        verbose_name_plural = "Auditorías"

    def __str__(self):
        return f"{self.fecha_hora} - {self.modulo} - {self.accion}"
