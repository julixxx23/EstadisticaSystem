"""
Generador de reportes en formato DOCX con formato institucional
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime


class GeneradorDOCX:
    """
    Clase para generar reportes DOCX con formato institucional
    """

    def __init__(self, ruta_salida, titulo="REPORTE DE DISTRIBUCIÓN DE FRECUENCIA"):
        """
        Inicializa el generador de DOCX

        Args:
            ruta_salida: Ruta donde se guardará el DOCX
            titulo: Título del reporte
        """
        self.ruta_salida = ruta_salida
        self.titulo = titulo
        self.doc = Document()
        self._configurar_documento()

    def _configurar_documento(self):
        """
        Configura los márgenes y estilos del documento
        """
        sections = self.doc.sections
        for section in sections:
            section.top_margin = Inches(1)
            section.bottom_margin = Inches(1)
            section.left_margin = Inches(0.8)
            section.right_margin = Inches(0.8)

    def _set_cell_background(self, cell, color):
        """
        Establece el color de fondo de una celda

        Args:
            cell: Celda de la tabla
            color: Color en formato RGB (tupla)
        """
        shading_elm = OxmlElement('w:shd')
        shading_elm.set(qn('w:fill'), color)
        cell._element.get_or_add_tcPr().append(shading_elm)

    def agregar_encabezado_institucional(self, nombre_institucion, departamento=None):
        """
        Agrega el encabezado institucional al documento

        Args:
            nombre_institucion: Nombre de la institución
            departamento: Departamento o facultad (opcional)
        """
        # Nombre de la institución
        encabezado = self.doc.add_heading(nombre_institucion, level=1)
        encabezado.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = encabezado.runs[0]
        run.font.color.rgb = RGBColor(0, 51, 102)
        run.font.size = Pt(16)

        # Departamento si existe
        if departamento:
            dept = self.doc.add_paragraph(departamento)
            dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
            dept_run = dept.runs[0]
            dept_run.font.size = Pt(11)
            dept_run.font.color.rgb = RGBColor(102, 102, 102)

        # Espacio
        self.doc.add_paragraph()

        # Título del reporte
        titulo = self.doc.add_heading(self.titulo, level=2)
        titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        titulo_run = titulo.runs[0]
        titulo_run.font.size = Pt(14)

        # Espacio
        self.doc.add_paragraph()

    def agregar_tabla_frecuencia(self, df, totales, tipo='no_agrupado'):
        """
        Agrega la tabla de frecuencia al documento

        Args:
            df: DataFrame con los datos de la tabla
            totales: Diccionario con los totales
            tipo: 'no_agrupado' o 'agrupado'
        """
        # Determinar número de columnas
        if tipo == 'agrupado':
            num_cols = 12
            headers = ['Rango', 'x', 'f', 'Fr', 'Fr %', 'F. Acum', 'x·f', 'x-μ', '(x-μ)²', 'f·(x-μ)²', '(x-μ)³', 'f·(x-μ)³']
        else:
            num_cols = 11
            headers = ['x', 'f', 'Fr', 'Fr %', 'F. Acum', 'x·f', 'x-μ', '(x-μ)²', 'f·(x-μ)²', '(x-μ)³', 'f·(x-μ)³']

        # Crear tabla
        num_rows = len(df) + 2  # +1 para encabezado, +1 para totales
        tabla = self.doc.add_table(rows=num_rows, cols=num_cols)
        tabla.style = 'Light Grid Accent 1'

        # Encabezado
        header_cells = tabla.rows[0].cells
        for i, header in enumerate(headers):
            header_cells[i].text = header
            # Formato del encabezado
            for paragraph in header_cells[i].paragraphs:
                for run in paragraph.runs:
                    run.font.bold = True
                    run.font.size = Pt(9)
                    run.font.color.rgb = RGBColor(255, 255, 255)
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            self._set_cell_background(header_cells[i], '4472C4')

        # Datos
        for idx, row in df.iterrows():
            row_cells = tabla.rows[idx + 1].cells

            if tipo == 'agrupado':
                valores = [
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
            else:
                valores = [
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

            for i, valor in enumerate(valores):
                row_cells[i].text = valor
                for paragraph in row_cells[i].paragraphs:
                    for run in paragraph.runs:
                        run.font.size = Pt(8)
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Fila de totales
        totales_row = tabla.rows[-1].cells

        if tipo == 'agrupado':
            valores_totales = [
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
        else:
            valores_totales = [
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

        for i, valor in enumerate(valores_totales):
            totales_row[i].text = valor
            for paragraph in totales_row[i].paragraphs:
                for run in paragraph.runs:
                    run.font.bold = True
                    run.font.size = Pt(8)
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            self._set_cell_background(totales_row[i], 'D9E1F2')

        # Espacio después de la tabla
        self.doc.add_paragraph()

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
        titulo = self.doc.add_heading('CÁLCULOS ESTADÍSTICOS', level=3)
        titulo_run = titulo.runs[0]
        titulo_run.font.size = Pt(12)

        # Media
        p_media = self.doc.add_paragraph()
        p_media.add_run('Media (μ):\n').bold = True
        p_media.add_run(f'μ = Σ(x·f) / n = {totales["x·f"]:.2f} / {n} = ')
        run_resultado = p_media.add_run(f'{media:.4f}')
        run_resultado.bold = True
        run_resultado.font.color.rgb = RGBColor(0, 102, 204)

        # Varianza
        p_varianza = self.doc.add_paragraph()
        p_varianza.add_run('Varianza (σ²):\n').bold = True
        p_varianza.add_run(f'σ² = Σf(x-μ)² / (n-1) = {totales["f·(x-μ)²"]:.2f} / {n-1} = ')
        run_resultado = p_varianza.add_run(f'{varianza:.4f}')
        run_resultado.bold = True
        run_resultado.font.color.rgb = RGBColor(0, 102, 204)

        # Desviación estándar
        p_desv = self.doc.add_paragraph()
        p_desv.add_run('Desviación Estándar (σ):\n').bold = True
        p_desv.add_run(f'σ = √σ² = √{varianza:.4f} = ')
        run_resultado = p_desv.add_run(f'{desv_std:.4f}')
        run_resultado.bold = True
        run_resultado.font.color.rgb = RGBColor(0, 102, 204)

        # Asimetría
        p_asimetria = self.doc.add_paragraph()
        p_asimetria.add_run('Coeficiente de Asimetría:\n').bold = True
        p_asimetria.add_run(f'As = [Σf(x-μ)³ / n] / σ³ = [{totales["f·(x-μ)³"]:.2f} / {n}] / {desv_std:.4f}³ = ')
        run_resultado = p_asimetria.add_run(f'{asimetria:.4f}')
        run_resultado.bold = True
        run_resultado.font.color.rgb = RGBColor(0, 102, 204)

    def agregar_interpretacion(self, interpretacion):
        """
        Agrega la interpretación de la asimetría

        Args:
            interpretacion: Texto de interpretación
        """
        # Espacio
        self.doc.add_paragraph()

        # Título
        titulo = self.doc.add_heading('INTERPRETACIÓN', level=3)
        titulo_run = titulo.runs[0]
        titulo_run.font.size = Pt(12)

        # Interpretación
        p_interpretacion = self.doc.add_paragraph(interpretacion)
        run = p_interpretacion.runs[0]
        run.font.italic = True
        run.font.size = Pt(11)

    def agregar_pie_pagina(self):
        """
        Agrega información del pie de página
        """
        # Espacio
        self.doc.add_paragraph()

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        pie = self.doc.add_paragraph(f"Generado automáticamente el {fecha}")
        run = pie.runs[0]
        run.font.italic = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(128, 128, 128)
        pie.alignment = WD_ALIGN_PARAGRAPH.CENTER

    def generar(self):
        """
        Genera el documento DOCX
        """
        self.doc.save(self.ruta_salida)
        return self.ruta_salida


def generar_reporte_docx(resultado, ruta_salida, nombre_institucion="INSTITUCIÓN EDUCATIVA",
                         departamento="Departamento de Estadística"):
    """
    Función principal para generar un reporte DOCX completo

    Args:
        resultado: Diccionario con los resultados del análisis
        ruta_salida: Ruta donde se guardará el DOCX
        nombre_institucion: Nombre de la institución
        departamento: Departamento o facultad

    Returns:
        Ruta del archivo generado
    """
    generador = GeneradorDOCX(ruta_salida)

    # Agregar encabezado institucional
    generador.agregar_encabezado_institucional(nombre_institucion, departamento)

    # Agregar tabla de frecuencia
    generador.agregar_tabla_frecuencia(
        resultado['tabla'],
        resultado['totales'],
        resultado['tipo']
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
    generador.agregar_interpretacion(resultado['interpretacion_asimetria'])

    # Agregar pie de página
    generador.agregar_pie_pagina()

    # Generar DOCX
    return generador.generar()
