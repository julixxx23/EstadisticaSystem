"""
Generador de reportes en formato PDF con formato institucional
"""
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfgen import canvas
from datetime import datetime
import os
import numpy as np


class GeneradorPDF:
    """
    Clase para generar reportes PDF con formato institucional
    """

    def __init__(self, ruta_salida, titulo="REPORTE DE DISTRIBUCIÓN DE FRECUENCIA"):
        """
        Inicializa el generador de PDF

        Args:
            ruta_salida: Ruta donde se guardará el PDF
            titulo: Título del reporte
        """
        self.ruta_salida = ruta_salida
        self.titulo = titulo
        self.doc = SimpleDocTemplate(
            ruta_salida,
            pagesize=letter,
            rightMargin=50,
            leftMargin=50,
            topMargin=100,
            bottomMargin=50
        )
        self.elementos = []
        self.styles = getSampleStyleSheet()
        self._crear_estilos_personalizados()

    def _crear_estilos_personalizados(self):
        """
        Crea estilos personalizados para el documento
        """
        # Estilo para encabezado institucional
        self.styles.add(ParagraphStyle(
            name='EncabezadoInstitucional',
            parent=self.styles['Heading1'],
            fontSize=14,
            textColor=colors.HexColor('#003366'),
            alignment=TA_CENTER,
            spaceAfter=6,
            fontName='Helvetica-Bold'
        ))

        # Estilo para subtítulo
        self.styles.add(ParagraphStyle(
            name='Subtitulo',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#666666'),
            alignment=TA_CENTER,
            spaceAfter=20
        ))

        # Estilo para título del reporte
        self.styles.add(ParagraphStyle(
            name='TituloReporte',
            parent=self.styles['Heading2'],
            fontSize=12,
            textColor=colors.black,
            alignment=TA_CENTER,
            spaceAfter=20,
            fontName='Helvetica-Bold'
        ))

        # Estilo para fórmulas
        self.styles.add(ParagraphStyle(
            name='Formula',
            parent=self.styles['Normal'],
            fontSize=10,
            alignment=TA_LEFT,
            spaceAfter=6,
            leftIndent=20
        ))

    def agregar_encabezado_institucional(self, nombre_institucion, centro_universitario=None,
                                         carrera=None, codigo_curso=None, ruta_logo=None):
        """
        Agrega el encabezado institucional al documento

        Args:
            nombre_institucion: Nombre de la institución
            centro_universitario: Centro universitario (opcional)
            carrera: Nombre de la carrera (opcional)
            codigo_curso: Código y nombre del curso (opcional)
            ruta_logo: Ruta al archivo del logo (opcional)
        """
        # Agregar logo si existe
        if ruta_logo and os.path.exists(ruta_logo):
            try:
                logo = Image(ruta_logo, width=2*inch, height=0.7*inch)
                logo.hAlign = 'CENTER'
                self.elementos.append(logo)
                self.elementos.append(Spacer(1, 0.1 * inch))
            except Exception as e:
                print(f"Error al cargar el logo: {e}")

        # Nombre de la institución
        encabezado = Paragraph(nombre_institucion, self.styles['EncabezadoInstitucional'])
        self.elementos.append(encabezado)

        # Centro universitario
        if centro_universitario:
            centro = Paragraph(centro_universitario, self.styles['Subtitulo'])
            self.elementos.append(centro)

        # Carrera
        if carrera:
            carr = Paragraph(carrera, self.styles['Subtitulo'])
            self.elementos.append(carr)

        # Línea separadora
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Título del reporte
        titulo = Paragraph(self.titulo, self.styles['TituloReporte'])
        self.elementos.append(titulo)

        # Código del curso
        if codigo_curso:
            codigo = Paragraph(codigo_curso, self.styles['Subtitulo'])
            self.elementos.append(codigo)

        self.elementos.append(Spacer(1, 0.2 * inch))

    def agregar_datos_originales(self, datos_originales):
        """
        Agrega la sección de DATOS mostrando los valores originales en formato matriz

        Args:
            datos_originales: Lista con los valores originales
        """
        # Título de la sección
        titulo = Paragraph("<b>DATOS:</b>", self.styles['Heading3'])
        self.elementos.append(titulo)
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Organizar datos en filas de 5 columnas
        n_cols = 5
        datos_texto = []
        fila_actual = []

        for i, valor in enumerate(datos_originales):
            fila_actual.append(str(int(valor) if valor == int(valor) else valor))
            if (i + 1) % n_cols == 0:
                datos_texto.append(", ".join(fila_actual))
                fila_actual = []

        # Agregar última fila si quedaron datos
        if fila_actual:
            datos_texto.append(", ".join(fila_actual))

        # Crear párrafos para cada fila
        for linea in datos_texto:
            p = Paragraph(linea, self.styles['Normal'])
            self.elementos.append(p)

        self.elementos.append(Spacer(1, 0.1 * inch))

        # Total de datos
        total_texto = f"<b>Total de datos (N): {len(datos_originales)}</b>"
        p_total = Paragraph(total_texto, self.styles['Normal'])
        self.elementos.append(p_total)

        self.elementos.append(Spacer(1, 0.2 * inch))

    def agregar_tabla_frecuencia(self, df, totales, tipo='no_agrupado', nombre_variable='x'):
        """
        Agrega la tabla de frecuencia al documento

        Args:
            df: DataFrame con los datos de la tabla
            totales: Diccionario con los totales
            tipo: 'no_agrupado' o 'agrupado'
            nombre_variable: Nombre de la variable a mostrar (ej: 'Edad(x)', 'x')
        """
        # Título de la sección
        titulo_tabla = Paragraph("<b>TABLA DE FRECUENCIA:</b>", self.styles['Heading3'])
        self.elementos.append(titulo_tabla)
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Preparar datos para la tabla
        if tipo == 'agrupado':
            # Para datos agrupados, incluir columna de rangos
            headers = ['Rango', nombre_variable, 'Frecuencia(f)', 'Fr', 'Fr %', 'F Acum', 'x·f', 'x-μ', '(x-μ)²', 'f(x-μ)²', '(x-μ)³', 'f(x-μ)³']
            data = [headers]

            for _, row in df.iterrows():
                fila = [
                    row['Rango'],
                    f"{row['x']:.2f}",
                    str(int(row['f'])),
                    f"{row['Fr']:.4f}",
                    f"{row['Fr%']:.2f}",
                    str(int(row['F_Acum'])),
                    f"{row['x·f']:.2f}",
                    f"{row['x-μ']:.2f}",
                    f"{row['(x-μ)²']:.2f}",
                    f"{row['f·(x-μ)²']:.2f}",
                    f"{row['(x-μ)³']:.2f}",
                    f"{row['f·(x-μ)³']:.2f}"
                ]
                data.append(fila)

            # Fila de totales
            totales_fila = [
                'TOTALES',
                '',
                str(int(totales['f'])),
                f"{totales['Fr']:.4f}",
                f"{totales['Fr%']:.2f}",
                '',
                f"{totales['x·f']:.2f}",
                '',
                '',
                f"{totales['f·(x-μ)²']:.2f}",
                '',
                f"{totales['f·(x-μ)³']:.2f}"
            ]
            data.append(totales_fila)

        else:
            # Para datos no agrupados
            headers = [nombre_variable, 'Frecuencia(f)', 'Fr', 'Fr %', 'F Acum', 'x·f', 'x-μ', '(x-μ)²', 'f(x-μ)²', '(x-μ)³', 'f(x-μ)³']
            data = [headers]

            for _, row in df.iterrows():
                fila = [
                    f"{row['x']:.2f}",
                    str(int(row['f'])),
                    f"{row['Fr']:.4f}",
                    f"{row['Fr%']:.2f}",
                    str(int(row['F_Acum'])),
                    f"{row['x·f']:.2f}",
                    f"{row['x-μ']:.2f}",
                    f"{row['(x-μ)²']:.2f}",
                    f"{row['f·(x-μ)²']:.2f}",
                    f"{row['(x-μ)³']:.2f}",
                    f"{row['f·(x-μ)³']:.2f}"
                ]
                data.append(fila)

            # Fila de totales
            totales_fila = [
                'TOTALES',
                str(int(totales['f'])),
                f"{totales['Fr']:.4f}",
                f"{totales['Fr%']:.2f}",
                '',
                f"{totales['x·f']:.2f}",
                '',
                '',
                f"{totales['f·(x-μ)²']:.2f}",
                '',
                f"{totales['f·(x-μ)³']:.2f}"
            ]
            data.append(totales_fila)

        # Crear tabla
        if tipo == 'agrupado':
            col_widths = [0.7*inch, 0.5*inch, 0.4*inch, 0.5*inch, 0.5*inch, 0.6*inch, 0.5*inch, 0.5*inch, 0.6*inch, 0.7*inch, 0.6*inch, 0.7*inch]
        else:
            col_widths = [0.5*inch, 0.4*inch, 0.5*inch, 0.5*inch, 0.6*inch, 0.5*inch, 0.5*inch, 0.6*inch, 0.7*inch, 0.6*inch, 0.7*inch]

        tabla = Table(data, colWidths=col_widths)

        # Estilo de la tabla
        estilo = TableStyle([
            # Encabezado
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4472C4')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),

            # Cuerpo de la tabla
            ('ALIGN', (0, 1), (-1, -2), 'CENTER'),
            ('FONTNAME', (0, 1), (-1, -2), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -2), 8),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),

            # Fila de totales
            ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#D9E1F2')),
            ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, -1), (-1, -1), 8),
            ('ALIGN', (0, -1), (-1, -1), 'CENTER'),
        ])

        tabla.setStyle(estilo)
        self.elementos.append(tabla)
        self.elementos.append(Spacer(1, 0.3 * inch))

    def agregar_calculos(self, media, varianza, desv_std, asimetria, n, totales):
        """
        Agrega la sección de cálculos estadísticos

        Args:
            media: Media aritmética
            varianza: Varianza
            desv_std: Desviación estándar
            asimetria: Coeficiente de asimetría
            n: Tamaño de la muestra
            totales: Diccionario con totales de la tabla
        """
        # Título de la sección
        titulo = Paragraph("<b>CÁLCULOS:</b>", self.styles['Heading3'])
        self.elementos.append(titulo)
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Media
        formula_media = f"""
        <b>Cálculo de la media</b><br/>
        μ = Σ(x·f)/N = {totales['x·f']:.2f}/{n} = <b>{media:.1f}</b>
        """
        self.elementos.append(Paragraph(formula_media, self.styles['Formula']))
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Varianza (usando N en lugar de n-1 para varianza poblacional)
        varianza_poblacional = totales['f·(x-μ)²'] / n
        formula_varianza = f"""
        <b>Cálculo de la varianza</b><br/>
        σ² = Σf(x-μ)²/N = {totales['f·(x-μ)²']:.2f}/{n} = <b>{varianza_poblacional:.2f}</b>
        """
        self.elementos.append(Paragraph(formula_varianza, self.styles['Formula']))
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Desviación estándar
        desv_std_poblacional = np.sqrt(varianza_poblacional)
        formula_desv = f"""
        <b>Cálculo de la Desviación Estándar</b><br/>
        σ = √σ² = √{varianza_poblacional:.2f} ≈ <b>{desv_std_poblacional:.4f}</b>
        """
        self.elementos.append(Paragraph(formula_desv, self.styles['Formula']))
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Asimetría
        denominador_asimetria = n * (desv_std_poblacional ** 3)
        formula_asimetria = f"""
        <b>Cálculo de Asimetría</b><br/>
        g₁ = Σf(x-μ)³/(N·σ³) = {totales['f·(x-μ)³']:.2f}/({n}·({desv_std_poblacional:.4f})³) = {totales['f·(x-μ)³']:.2f}/{denominador_asimetria:.2f} ≈ <b>{asimetria:.3f}</b>
        """
        self.elementos.append(Paragraph(formula_asimetria, self.styles['Formula']))

    def agregar_interpretacion(self, asimetria):
        """
        Agrega la interpretación de la asimetría

        Args:
            asimetria: Valor del coeficiente de asimetría
        """
        self.elementos.append(Spacer(1, 0.2 * inch))

        # Título
        titulo = Paragraph("<b>Interpretación:</b>", self.styles['Heading3'])
        self.elementos.append(titulo)
        self.elementos.append(Spacer(1, 0.1 * inch))

        # Generar interpretación detallada
        if abs(asimetria) < 0.2:
            interpretacion = f"la asimetría es {asimetria:.3f}, lo cual es muy cercano a cero: la distribución es prácticamente simétrica."
        elif 0.2 <= asimetria < 0.5:
            interpretacion = f"la asimetría es ligeramente positiva ({asimetria:.3f}): la distribución presenta una cola muy suave hacia la derecha, pero en la práctica es casi simétrica."
        elif -0.5 < asimetria <= -0.2:
            interpretacion = f"la asimetría es ligeramente negativa ({asimetria:.3f}): la distribución presenta una cola muy suave hacia la izquierda, pero en la práctica es casi simétrica."
        elif asimetria >= 0.5:
            interpretacion = f"la asimetría es positiva ({asimetria:.3f}): la distribución está sesgada hacia la derecha, con una cola más larga del lado positivo."
        else:
            interpretacion = f"la asimetría es negativa ({asimetria:.3f}): la distribución está sesgada hacia la izquierda, con una cola más larga del lado negativo."

        # Interpretación
        texto = Paragraph(interpretacion, self.styles['Normal'])
        self.elementos.append(texto)

    def agregar_pie_pagina(self):
        """
        Agrega información del pie de página
        """
        self.elementos.append(Spacer(1, 0.3 * inch))

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        pie = Paragraph(
            f"<i>Generado automáticamente el {fecha}</i>",
            self.styles['Normal']
        )
        self.elementos.append(pie)

    def generar(self):
        """
        Genera el documento PDF
        """
        self.doc.build(self.elementos)
        return self.ruta_salida


def generar_reporte_pdf(resultado, ruta_salida, nombre_institucion="UNIVERSIDAD MARIANO GÁLVEZ DE GUATEMALA",
                        centro_universitario="CENTRO UNIVERSITARIO EL NARANJO",
                        carrera="INGENIERÍA EN SISTEMAS DE INFORMACIÓN",
                        codigo_curso="9390-019-ESTADÍSTICA I",
                        nombre_variable="Edad(x)",
                        datos_originales=None,
                        ruta_logo=None):
    """
    Función principal para generar un reporte PDF completo

    Args:
        resultado: Diccionario con los resultados del análisis
        ruta_salida: Ruta donde se guardará el PDF
        nombre_institucion: Nombre de la institución
        centro_universitario: Centro universitario
        carrera: Nombre de la carrera
        codigo_curso: Código y nombre del curso
        nombre_variable: Nombre de la variable (ej: 'Edad(x)')
        datos_originales: Lista con los datos originales (opcional)
        ruta_logo: Ruta al archivo del logo (opcional)

    Returns:
        Ruta del archivo generado
    """
    generador = GeneradorPDF(ruta_salida, titulo="REPORTE DISTRIBUCIÓN DE FRECUENCIA")

    # Agregar encabezado institucional
    generador.agregar_encabezado_institucional(
        nombre_institucion,
        centro_universitario,
        carrera,
        codigo_curso,
        ruta_logo
    )

    # Agregar datos originales si están disponibles
    if datos_originales:
        generador.agregar_datos_originales(datos_originales)

    # Agregar tabla de frecuencia
    generador.agregar_tabla_frecuencia(
        resultado['tabla'],
        resultado['totales'],
        resultado['tipo'],
        nombre_variable
    )

    # Agregar cálculos
    generador.agregar_calculos(
        resultado['media'],
        resultado['varianza'],
        resultado['desviacion_estandar'],
        resultado['asimetria'],
        resultado['n'],
        resultado['totales']
    )

    # Agregar interpretación
    generador.agregar_interpretacion(resultado['asimetria'])

    # Agregar pie de página
    generador.agregar_pie_pagina()

    # Generar PDF
    return generador.generar()
