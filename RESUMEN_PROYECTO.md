# Resumen del Proyecto: Sistema de Análisis Estadístico

## Descripción General

Sistema web desarrollado con **Django** y **Pandas** que permite realizar análisis estadístico completo de datos numéricos contenidos en archivos de texto (.txt), generando reportes profesionales en formato **PDF** y **DOCX** con formato institucional personalizable.

---

## Funcionalidades Principales

### 1. Carga de Archivos
- Permite seleccionar archivos .txt del equipo del usuario
- Valida que los datos sean numéricos
- Soporta datos separados por comas (en una o varias líneas)

### 2. Análisis Automático
- **Datos No Agrupados** (≤ 5 valores únicos):
  - Tabla de frecuencia simple
  - Cada valor único con su frecuencia

- **Datos Agrupados** (> 5 valores únicos):
  - Aplica regla de Sturges: `k = 1 + 3.322 × log₁₀(n)`
  - Crea intervalos de clase
  - Usa marcas de clase para cálculos

### 3. Tabla de Distribución de Frecuencia

Incluye todas las columnas requeridas:

| Columna | Descripción |
|---------|-------------|
| x | Valor o marca de clase |
| f | Frecuencia |
| Fr | Frecuencia relativa |
| Fr % | Frecuencia relativa porcentual |
| F. Acum | Frecuencia acumulada |
| x·f | Producto de valor por frecuencia |
| x-μ | Desviación respecto a la media |
| (x-μ)² | Desviación al cuadrado |
| f·(x-μ)² | Producto para varianza |
| (x-μ)³ | Desviación al cubo |
| f·(x-μ)³ | Producto para asimetría |

**Fila de totales obligatoria** con valores calculados

### 4. Cálculos Estadísticos

Con fórmulas completas y valores calculados:

1. **Media (μ)**: `μ = Σ(x·f) / n`
2. **Varianza (σ²)**: `σ² = Σf(x-μ)² / (n-1)`
3. **Desviación Estándar (σ)**: `σ = √σ²`
4. **Coeficiente de Asimetría**: `As = [Σf(x-μ)³ / n] / σ³`

### 5. Interpretación Automática

El sistema interpreta la asimetría:

- **As > 0.5**: Asimetría positiva (sesgo a la derecha)
- **-0.5 ≤ As ≤ 0.5**: Ligeramente asimétrica o simétrica
- **As < -0.5**: Asimetría negativa (sesgo a la izquierda)

### 6. Generación de Reportes

**Formato PDF**:
- ReportLab para generación
- Diseño profesional con colores institucionales
- Encabezado personalizable

**Formato DOCX**:
- python-docx para generación
- Compatible con Microsoft Word
- Formato editable

Ambos formatos incluyen:
- Encabezado institucional (personalizable)
- Tabla de frecuencia completa
- Cálculos con fórmulas
- Interpretación de resultados
- Fecha y hora de generación

---

## Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                    INTERFAZ WEB (Bootstrap 5)               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Cargar     │  │  Visualizar  │  │   Exportar   │     │
│  │   Archivo    │→ │  Resultados  │→ │  PDF/DOCX    │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    CAPA DE VISTAS (Django)                  │
│  • Carga y validación de archivos                          │
│  • Gestión de sesiones                                     │
│  • Control de flujo de la aplicación                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│               MÓDULO DE ANÁLISIS (Pandas/NumPy)             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  AnalizadorEstadistico                               │  │
│  │  • Clasificación de datos                            │  │
│  │  • Generación de tablas de frecuencia                │  │
│  │  • Cálculos estadísticos                             │  │
│  │  • Interpretación de resultados                      │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              GENERADORES DE REPORTES                        │
│  ┌──────────────────┐       ┌──────────────────┐          │
│  │ GeneradorPDF     │       │ GeneradorDOCX    │          │
│  │ (ReportLab)      │       │ (python-docx)    │          │
│  └──────────────────┘       └──────────────────┘          │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  ALMACENAMIENTO (SQLite)                    │
│  • Historial de análisis                                   │
│  • Archivos cargados                                       │
│  • Metadatos                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## Estructura de Archivos

```
Estadistica/
├── analisis/                           # Aplicación principal
│   ├── estadisticas.py                 # Motor de análisis estadístico
│   │   └── AnalizadorEstadistico       # Clase principal
│   ├── generador_pdf.py                # Generador de reportes PDF
│   │   └── GeneradorPDF                # Clase para PDF
│   ├── generador_docx.py               # Generador de reportes DOCX
│   │   └── GeneradorDOCX               # Clase para DOCX
│   ├── models.py                       # Modelo ArchivoAnalisis
│   ├── views.py                        # Vistas de la aplicación
│   ├── urls.py                         # URLs de la aplicación
│   ├── admin.py                        # Configuración del admin
│   └── templates/analisis/             # Plantillas HTML
│       ├── base.html                   # Plantilla base
│       ├── index.html                  # Página principal
│       └── resultado.html              # Página de resultados
├── estadistica_proyecto/               # Configuración del proyecto
│   ├── settings.py                     # Configuración Django
│   └── urls.py                         # URLs principales
├── media/                              # Archivos generados
│   ├── temp/                           # Archivos temporales
│   ├── reportes/                       # Reportes PDF/DOCX
│   └── archivos/                       # Archivos cargados
├── manage.py                           # Script de gestión Django
├── requirements.txt                    # Dependencias
├── setup.py                            # Script de instalación
├── iniciar.bat                         # Script de inicio (Windows)
├── ejemplo_datos.txt                   # Archivo de ejemplo
├── README.md                           # Documentación completa
├── INICIO_RAPIDO.md                    # Guía de inicio rápido
└── .gitignore                          # Archivos ignorados por Git
```

---

## Tecnologías Utilizadas

### Backend
- **Django 4.2+**: Framework web
- **Python 3.8+**: Lenguaje de programación

### Análisis de Datos
- **Pandas 2.0+**: Manipulación de datos y DataFrames
- **NumPy 1.24+**: Cálculos numéricos
- **SciPy 1.10+**: Funciones estadísticas avanzadas

### Generación de Documentos
- **ReportLab 4.0+**: Generación de PDF
- **python-docx 1.1+**: Generación de DOCX
- **Pillow 10.0+**: Procesamiento de imágenes

### Frontend
- **Bootstrap 5**: Framework CSS
- **Bootstrap Icons**: Iconos
- **HTML5/CSS3**: Interfaz de usuario

### Base de Datos
- **SQLite**: Base de datos (desarrollo)

---

## Flujo de Trabajo

```
1. Usuario carga archivo .txt
           ↓
2. Sistema valida formato y datos
           ↓
3. AnalizadorEstadistico procesa datos
           ↓
4. Determina tipo (agrupado/no agrupado)
           ↓
5. Genera tabla de frecuencia
           ↓
6. Calcula estadísticas
           ↓
7. Interpreta resultados
           ↓
8. Muestra resultados en pantalla
           ↓
9. Usuario personaliza encabezado
           ↓
10. Genera reporte PDF o DOCX
           ↓
11. Descarga automática del archivo
```

---

## Casos de Uso

### Uso Académico
- Análisis de calificaciones de estudiantes
- Procesamiento de datos de experimentos
- Ejercicios de estadística descriptiva
- Proyectos de investigación

### Uso Profesional
- Análisis de datos de encuestas
- Reportes de indicadores de gestión
- Análisis de datos de producción
- Estudios de mercado

### Uso Institucional
- Reportes con formato corporativo
- Análisis de datos departamentales
- Presentaciones estadísticas
- Documentación de procesos

---

## Ventajas del Sistema

1. **Automatización Completa**
   - Sin cálculos manuales
   - Detección automática del tipo de análisis
   - Interpretación incluida

2. **Formato Profesional**
   - Reportes listos para presentar
   - Personalización institucional
   - Múltiples formatos de salida

3. **Precisión Garantizada**
   - Usa bibliotecas estadísticas estándar
   - Fórmulas validadas
   - Cálculos de precisión doble

4. **Facilidad de Uso**
   - Interfaz intuitiva
   - Sin conocimientos técnicos requeridos
   - Proceso guiado paso a paso

5. **Flexibilidad**
   - Acepta cualquier conjunto de datos numéricos
   - Adapta el análisis automáticamente
   - Personalizable

---

## Instalación y Uso

### Instalación Rápida

```bash
# 1. Ejecutar script de configuración
python setup.py

# 2. Iniciar servidor
python manage.py runserver

# 3. Abrir navegador
http://127.0.0.1:8000/
```

### Uso Básico

1. Preparar archivo `.txt` con datos separados por comas
2. Cargar archivo en la interfaz web
3. Ver resultados del análisis
4. Personalizar encabezado institucional
5. Descargar reporte en PDF o DOCX

---

## Mantenimiento y Escalabilidad

### Fácil Mantenimiento
- Código modular y documentado
- Separación de responsabilidades
- Pruebas unitarias posibles

### Escalable
- Puede conectarse a otras bases de datos
- Posibilidad de añadir más formatos de salida
- Extensible con nuevos tipos de análisis

---

## Conclusión

Sistema completo y profesional que automatiza el proceso de análisis estadístico descriptivo, desde la carga de datos hasta la generación de reportes institucionales, cumpliendo con todos los requisitos especificados:

✅ Carga de archivos .txt
✅ Validación de datos numéricos
✅ Detección automática de tipo de análisis
✅ Tabla de frecuencia completa con todas las columnas
✅ Cálculos estadísticos con fórmulas
✅ Interpretación automática
✅ Generación de PDF y DOCX
✅ Formato institucional personalizable
✅ Datos agrupados y no agrupados
✅ Interfaz web profesional

**¡Sistema listo para usar!**
