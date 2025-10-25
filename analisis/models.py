from django.db import models
from django.utils import timezone


class ArchivoAnalisis(models.Model):
    """
    Modelo para almacenar archivos de texto cargados por el usuario
    """
    archivo = models.FileField(upload_to='archivos/')
    nombre_original = models.CharField(max_length=255)
    fecha_carga = models.DateTimeField(default=timezone.now)
    datos_procesados = models.TextField(blank=True, null=True)  # JSON con resultados

    class Meta:
        verbose_name = 'Archivo de Análisis'
        verbose_name_plural = 'Archivos de Análisis'
        ordering = ['-fecha_carga']

    def __str__(self):
        return f"{self.nombre_original} - {self.fecha_carga.strftime('%Y-%m-%d %H:%M')}"
