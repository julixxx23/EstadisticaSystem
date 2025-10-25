# Inicio Rápido - Sistema de Análisis Estadístico

## Instalación en 3 pasos

### 1. Instalar y configurar

Ejecutar el script de configuración:

```bash
python setup.py
```

Este script instalará todas las dependencias y configurará la base de datos automáticamente.

### 2. Iniciar el servidor

**Opción A: Usando el script de inicio (Windows)**
```bash
iniciar.bat
```

**Opción B: Comando manual**
```bash
python manage.py runserver
```

### 3. Abrir en el navegador

Ir a: http://127.0.0.1:8000/

## Uso Rápido

### 1. Preparar datos

Crear un archivo `.txt` con números separados por comas:

```
12,14,13,15,14,16,12,13,15,14
```

Se incluye un archivo de ejemplo: `ejemplo_datos.txt`

### 2. Cargar y analizar

1. Hacer clic en "Seleccione el archivo"
2. Elegir el archivo .txt
3. Hacer clic en "Procesar y Analizar Datos"

### 3. Ver resultados

El sistema mostrará:
- Tabla de frecuencia completa
- Media, varianza, desviación estándar
- Coeficiente de asimetría e interpretación

### 4. Exportar

1. Personalizar nombre de institución (opcional)
2. Descargar en PDF o DOCX

## Características Principales

- **Detección automática**: Datos agrupados vs. no agrupados
- **Tablas completas**: Todas las columnas necesarias
- **Cálculos precisos**: Fórmulas estadísticas estándar
- **Reportes profesionales**: Formato institucional personalizable
- **Interfaz moderna**: Diseño responsivo

## Criterio de Agrupación

- **≤ 5 valores únicos**: Datos no agrupados (tabla simple)
- **> 5 valores únicos**: Datos agrupados (usa regla de Sturges)

## Ejemplos de Archivos

### Datos no agrupados (resultado: 5 valores únicos)

```
12,12,12,13,13,13,13,14,14,14,14,14,15,15,15
```

### Datos agrupados (resultado: más de 5 valores únicos)

```
45,52,48,61,55,58,63,49,51,54,56,59,62,47,50,53,57,60,64,46
```

## Solución Rápida de Problemas

**Problema**: Error al instalar dependencias
**Solución**: Actualizar pip: `python -m pip install --upgrade pip`

**Problema**: Error de migraciones
**Solución**: Eliminar `db.sqlite3` y ejecutar `python manage.py migrate` nuevamente

**Problema**: Reportes no se descargan
**Solución**: Verificar que exista la carpeta `media/reportes/`

## Comandos Útiles

```bash
# Crear superusuario para acceder al admin
python manage.py createsuperuser

# Acceder al panel de administración
http://127.0.0.1:8000/admin/

# Limpiar base de datos
python manage.py flush

# Reiniciar migraciones
python manage.py migrate --run-syncdb
```

## Estructura de Archivos Generados

```
media/
├── temp/           # Archivos temporales (se eliminan automáticamente)
├── reportes/       # Reportes PDF y DOCX generados
└── archivos/       # Archivos cargados (histórico)
```

## Personalización Rápida

### Cambiar colores

Editar `analisis/templates/analisis/base.html`:

```css
:root {
    --primary-color: #003366;      /* Color principal */
    --secondary-color: #4472C4;    /* Color secundario */
    --accent-color: #D9E1F2;       /* Color de acento */
}
```

### Cambiar umbral de agrupación

Editar `analisis/estadisticas.py`, línea 22:

```python
self.es_agrupado = self.n > 5  # Cambiar 5 por el valor deseado
```

## Soporte

Para más información, consultar el archivo `README.md` completo.

## Tecnologías

- Django 4.2+
- Pandas 2.0+
- ReportLab 4.0+
- python-docx 1.1+
- Bootstrap 5
