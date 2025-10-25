from django.shortcuts import render, redirect
from django.http import FileResponse, JsonResponse, HttpResponse
from django.conf import settings
from django.contrib import messages
from .models import ArchivoAnalisis
from .estadisticas import leer_datos_txt, AnalizadorEstadistico
from .generador_pdf import generar_reporte_pdf
from .generador_docx import generar_reporte_docx
import os
import json
import numpy as np


def convertir_a_nativo(obj):
    """
    Convierte tipos de NumPy/Pandas a tipos nativos de Python para JSON
    """
    if isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convertir_a_nativo(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convertir_a_nativo(item) for item in obj]
    return obj


def index(request):
    """
    Vista principal - muestra el formulario de carga
    """
    return render(request, 'analisis/index.html')


def cargar_archivo(request):
    """
    Vista para cargar y procesar el archivo .txt
    """
    if request.method == 'POST':
        # Verificar que se haya subido un archivo
        if 'archivo' not in request.FILES:
            messages.error(request, 'No se ha seleccionado ningún archivo')
            return redirect('index')

        archivo = request.FILES['archivo']

        # Validar extensión
        if not archivo.name.endswith('.txt'):
            messages.error(request, 'Solo se permiten archivos .txt')
            return redirect('index')

        try:
            # Guardar archivo temporalmente
            ruta_temp = os.path.join(settings.MEDIA_ROOT, 'temp', archivo.name)
            os.makedirs(os.path.dirname(ruta_temp), exist_ok=True)

            with open(ruta_temp, 'wb+') as destination:
                for chunk in archivo.chunks():
                    destination.write(chunk)

            # Leer y validar datos
            datos = leer_datos_txt(ruta_temp)

            # Realizar análisis
            analizador = AnalizadorEstadistico(datos)
            resultado = analizador.analizar()

            # Convertir DataFrame a diccionario para almacenar
            resultado_json = {
                'tipo': resultado['tipo'],
                'tabla': convertir_a_nativo(resultado['tabla'].to_dict('records')),
                'totales': convertir_a_nativo(resultado['totales']),
                'media': float(resultado['media']),
                'varianza': float(resultado['varianza']),
                'desviacion_estandar': float(resultado['desviacion_estandar']),
                'asimetria': float(resultado['asimetria']),
                'interpretacion_asimetria': resultado['interpretacion_asimetria'],
                'n': int(resultado['n']),
                'datos_originales': convertir_a_nativo(datos)  # Guardar datos originales
            }

            # Guardar en la base de datos
            archivo_obj = ArchivoAnalisis.objects.create(
                nombre_original=archivo.name,
                datos_procesados=json.dumps(resultado_json)
            )

            # Guardar en sesión para acceso rápido
            request.session['ultimo_analisis_id'] = archivo_obj.id
            request.session['resultado'] = resultado_json

            messages.success(request, f'Archivo procesado correctamente. Se encontraron {len(datos)} valores.')

            return redirect('mostrar_resultado')

        except ValueError as e:
            messages.error(request, f'Error en los datos: {str(e)}')
            return redirect('index')
        except Exception as e:
            messages.error(request, f'Error al procesar el archivo: {str(e)}')
            return redirect('index')
        finally:
            # Limpiar archivo temporal
            if os.path.exists(ruta_temp):
                os.remove(ruta_temp)

    return redirect('index')


def mostrar_resultado(request):
    """
    Vista para mostrar los resultados del análisis
    """
    resultado_json = request.session.get('resultado')

    if not resultado_json:
        messages.error(request, 'No hay resultados para mostrar')
        return redirect('index')

    # Convertir el diccionario de tabla de vuelta a formato legible
    import pandas as pd
    resultado_json['tabla'] = pd.DataFrame(resultado_json['tabla'])

    context = {
        'resultado': resultado_json,
    }

    return render(request, 'analisis/resultado.html', context)


def generar_pdf(request):
    """
    Vista para generar y descargar el reporte en PDF
    """
    resultado_json = request.session.get('resultado')

    if not resultado_json:
        messages.error(request, 'No hay resultados para generar PDF')
        return redirect('index')

    try:
        # Obtener parámetros de personalización del formulario
        nombre_institucion = request.POST.get('nombre_institucion', 'UNIVERSIDAD MARIANO GÁLVEZ DE GUATEMALA')
        centro_universitario = request.POST.get('centro_universitario', 'CENTRO UNIVERSITARIO EL NARANJO')
        carrera = request.POST.get('carrera', 'INGENIERÍA EN SISTEMAS DE INFORMACIÓN')
        codigo_curso = request.POST.get('codigo_curso', '9390-019-ESTADÍSTICA I')
        nombre_variable = request.POST.get('nombre_variable', 'Edad(x)')

        # Convertir tabla de vuelta a DataFrame
        import pandas as pd
        resultado = resultado_json.copy()
        resultado['tabla'] = pd.DataFrame(resultado_json['tabla'])

        # Obtener datos originales
        datos_originales = resultado_json.get('datos_originales', None)

        # Ruta del logo
        ruta_logo = os.path.join(settings.BASE_DIR, 'analisis', 'static', 'analisis', 'img', 'logo.png')

        # Generar PDF
        nombre_archivo = f'reporte_{request.session.get("ultimo_analisis_id", "analisis")}.pdf'
        ruta_pdf = os.path.join(settings.MEDIA_ROOT, 'reportes', nombre_archivo)
        os.makedirs(os.path.dirname(ruta_pdf), exist_ok=True)

        generar_reporte_pdf(
            resultado,
            ruta_pdf,
            nombre_institucion=nombre_institucion,
            centro_universitario=centro_universitario,
            carrera=carrera,
            codigo_curso=codigo_curso,
            nombre_variable=nombre_variable,
            datos_originales=datos_originales,
            ruta_logo=ruta_logo
        )

        # Devolver archivo para descarga
        response = FileResponse(open(ruta_pdf, 'rb'), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{nombre_archivo}"'

        return response

    except Exception as e:
        messages.error(request, f'Error al generar PDF: {str(e)}')
        return redirect('mostrar_resultado')


def generar_docx(request):
    """
    Vista para generar y descargar el reporte en DOCX
    """
    resultado_json = request.session.get('resultado')

    if not resultado_json:
        messages.error(request, 'No hay resultados para generar DOCX')
        return redirect('index')

    try:
        # Obtener parámetros de personalización del formulario
        nombre_institucion = request.POST.get('nombre_institucion', 'REPORTE DISTRIBUCIÓN DE FRECUENCIA')
        departamento = request.POST.get('departamento', 'Ingenieria en Sistemas')

        # Convertir tabla de vuelta a DataFrame
        import pandas as pd
        resultado = resultado_json.copy()
        resultado['tabla'] = pd.DataFrame(resultado_json['tabla'])

        # Generar DOCX
        nombre_archivo = f'reporte_{request.session.get("ultimo_analisis_id", "analisis")}.docx'
        ruta_docx = os.path.join(settings.MEDIA_ROOT, 'reportes', nombre_archivo)
        os.makedirs(os.path.dirname(ruta_docx), exist_ok=True)

        generar_reporte_docx(resultado, ruta_docx, nombre_institucion, departamento)

        # Devolver archivo para descarga
        response = FileResponse(
            open(ruta_docx, 'rb'),
            content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        )
        response['Content-Disposition'] = f'attachment; filename="{nombre_archivo}"'

        return response

    except Exception as e:
        messages.error(request, f'Error al generar DOCX: {str(e)}')
        return redirect('mostrar_resultado')


def limpiar_sesion(request):
    """
    Vista para limpiar la sesión y comenzar un nuevo análisis
    """
    if 'resultado' in request.session:
        del request.session['resultado']
    if 'ultimo_analisis_id' in request.session:
        del request.session['ultimo_analisis_id']

    return redirect('index')
