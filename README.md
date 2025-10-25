


# Sistema de Análisis Estadístico con Django

Sistema web desarrollado con Django y Pandas para realizar análisis estadístico completo de datos numéricos, generando reportes profesionales en formato PDF y DOCX con formato institucional.

## Características

- **Carga de archivos .txt**: Permite seleccionar archivos de texto con datos numéricos separados por comas
- **Análisis automático**: Detecta si usar datos agrupados o no agrupados según la cantidad de valores únicos
- **Tabla de frecuencia completa**: Genera tablas con todas las columnas necesarias (f, Fr, Fr%, F.Acum, x·f, x-μ, (x-μ)², f·(x-μ)², (x-μ)³, f·(x-μ)³)
- **Cálculos estadísticos**: Media, varianza, desviación estándar y coeficiente de asimetría
- **Interpretación automática**: Analiza e interpreta la asimetría de la distribución
- **Exportación profesional**: Genera reportes en PDF y DOCX con formato institucional personalizable
- **Interfaz intuitiva**: Diseño moderno y responsivo con Bootstrap 5

## Requisitos

- Python 3.8 o superior
- Django 4.2 o superior
- Pandas 2.0 o superior
- ReportLab 4.0 o superior
- python-docx 1.1 o superior

## Instalación

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Crear superusuario (opcional)

```bash
python manage.py createsuperuser
```

### 4. Ejecutar servidor de desarrollo

```bash
python manage.py runserver
```

### 5. Acceder a la aplicación

Abrir el navegador en: http://127.0.0.1:8000/

## Uso

### 1. Preparar archivo de datos

Crear un archivo .txt con datos numéricos separados por comas. Ejemplo:

```
12,14,13,15,14,16,12,13,15,14,12,14,13,15,16
```

O en múltiples líneas:

```
12,14,13,15,14,
16,12,13,15,14,
12,14,13,15,16
```

### 2. Cargar archivo

1. Hacer clic en "Seleccione el archivo"
2. Elegir el archivo .txt
3. Hacer clic en "Procesar y Analizar Datos"

### 3. Ver resultados

El sistema mostrará:
- Tabla de distribución de frecuencia completa
- Cálculos estadísticos con fórmulas
- Interpretación de la asimetría

### 4. Exportar reporte

1. Personalizar el nombre de la institución y departamento (opcional)
2. Hacer clic en "Descargar PDF" o "Descargar DOCX"

## Estructura del Proyecto

```
Estadistica/
├── analisis/                    # Aplicación Django
│   ├── estadisticas.py         # Módulo de análisis estadístico
│   ├── generador_pdf.py        # Generador de reportes PDF
│   ├── generador_docx.py       # Generador de reportes DOCX
│   ├── models.py               # Modelos de base de datos
│   ├── views.py                # Vistas de Django
│   ├── urls.py                 # URLs de la aplicación
│   └── templates/              # Plantillas HTML
│       └── analisis/
│           ├── base.html       # Plantilla base
│           ├── index.html      # Página de carga
│           └── resultado.html  # Página de resultados
├── estadistica_proyecto/        # Configuración del proyecto
│   ├── settings.py             # Configuración
│   └── urls.py                 # URLs principales
├── media/                       # Archivos subidos
├── manage.py                    # Script de gestión Django
├── requirements.txt             # Dependencias
└── README.md                    # Este archivo
```

## Funcionamiento del Análisis

### Datos No Agrupados (≤ 5 valores únicos)

Cuando hay 5 o menos valores únicos, el sistema genera una tabla de frecuencia simple:

- Cada valor único se lista en la columna x
- Se calculan frecuencias para cada valor
- Se incluyen todas las columnas necesarias para los cálculos

### Datos Agrupados (> 5 valores únicos)

Cuando hay más de 5 valores únicos, el sistema:

1. Aplica la **regla de Sturges** para determinar el número de clases:
   ```
   k = 1 + 3.322 × log₁₀(n)
   ```

2. Calcula el rango y la amplitud de clase

3. Crea intervalos y calcula marcas de clase

4. Genera la tabla con columna adicional de rangos

### Cálculos Estadísticos

El sistema calcula:

1. **Media (μ)**:
   ```
   μ = Σ(x·f) / n
   ```

2. **Varianza (σ²)**:
   ```
   σ² = Σf(x-μ)² / (n-1)
   ```

3. **Desviación Estándar (σ)**:
   ```
   σ = √σ²
   ```

4. **Coeficiente de Asimetría**:
   ```
   As = [Σf(x-μ)³ / n] / σ³
   ```

### Interpretación de Asimetría

- **As > 0.5**: Asimetría positiva (sesgo a la derecha)
- **-0.5 ≤ As ≤ 0.5**: Ligeramente asimétrica o simétrica
- **As < -0.5**: Asimetría negativa (sesgo a la izquierda)

## Formato de Reportes

Los reportes generados (PDF y DOCX) incluyen:

1. **Encabezado institucional** personalizable:
   - Nombre de la institución
   - Departamento o facultad
   - Título del reporte

2. **Tabla de distribución de frecuencia** con:
   - Formato profesional con colores institucionales
   - Todas las columnas requeridas
   - Fila de totales destacada

3. **Cálculos estadísticos** con:
   - Fórmulas completas
   - Valores destacados
   - Presentación clara

4. **Interpretación** de los resultados

5. **Pie de página** con fecha y hora de generación

## Personalización

### Cambiar colores institucionales

Editar en `analisis/templates/analisis/base.html`:

```css
:root {
    --primary-color: #003366;
    --secondary-color: #4472C4;
    --accent-color: #D9E1F2;
}
```

### Modificar criterio de agrupación

Editar en `analisis/estadisticas.py`, línea 22:

```python
self.es_agrupado = self.n > 5  # Cambiar el valor 5
```

### Personalizar formato de reportes

Los generadores de PDF y DOCX están en archivos separados para facilitar la personalización:
- `analisis/generador_pdf.py`
- `analisis/generador_docx.py`

## Ejemplo de Uso

### Datos de entrada (datos.txt):

```
12,14,13,15,14,16,12,13,15,14
```

### Resultado:

El sistema generará una tabla de frecuencia y calculará:
- Media: 13.80
- Varianza: 2.18
- Desviación estándar: 1.48
- Asimetría: 0.15 (ligeramente asimétrica positiva)

## Solución de Problemas

### Error: "No se ha seleccionado ningún archivo"
- Asegurarse de seleccionar un archivo antes de hacer clic en "Procesar"

### Error: "El valor 'x' no es un número válido"
- Verificar que el archivo solo contenga números separados por comas
- No incluir letras o caracteres especiales

### Error: "No se encontraron datos numéricos"
- Verificar que el archivo no esté vacío
- Asegurarse de que los datos estén separados por comas

### Los reportes no se descargan
- Verificar que la carpeta `media/reportes/` tenga permisos de escritura
- Revisar la configuración de `MEDIA_ROOT` en `settings.py`

## Tecnologías Utilizadas

- **Backend**: Django 4.2+
- **Análisis de datos**: Pandas, NumPy, SciPy
- **Generación de PDF**: ReportLab
- **Generación de DOCX**: python-docx
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Base de datos**: SQLite (desarrollo)

## Licencia

Este proyecto fue desarrollado con fines educativos.

## Autor

Sistema de Análisis Estadístico - 2025

## Soporte

Para reportar problemas o solicitar características adicionales, crear un issue en el repositorio del proyecto.
