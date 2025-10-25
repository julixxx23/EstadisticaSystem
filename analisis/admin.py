from django.contrib import admin
from .models import ArchivoAnalisis


@admin.register(ArchivoAnalisis)
class ArchivoAnalisisAdmin(admin.ModelAdmin):
    """
    Configuración del administrador para ArchivoAnalisis
    """
    list_display = ('nombre_original', 'fecha_carga')
    list_filter = ('fecha_carga',)
    search_fields = ('nombre_original',)
    readonly_fields = ('fecha_carga',)
    ordering = ('-fecha_carga',)
