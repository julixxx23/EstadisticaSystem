"""
Módulo para el análisis estadístico de datos
"""
import pandas as pd
import numpy as np
from scipy import stats
import math


class AnalizadorEstadistico:
    """
    Clase para realizar análisis estadístico completo de datos numéricos
    """

    def __init__(self, datos):
        """
        Inicializa el analizador con los datos numéricos

        Args:
            datos: Lista de valores numéricos
        """
        self.datos = np.array(datos)
        self.n = len(datos)
        self.es_agrupado = self.n > 5  # Criterio: más de 5 valores únicos = datos agrupados

    def calcular_estadisticas_basicas(self):
        """
        Calcula media, varianza, desviación estándar y asimetría
        """
        media = np.mean(self.datos)
        varianza = np.var(self.datos, ddof=1)  # Varianza muestral
        desv_std = np.std(self.datos, ddof=1)

        # Calcular asimetría (coeficiente de Fisher)
        asimetria = stats.skew(self.datos, bias=False)

        return {
            'media': media,
            'varianza': varianza,
            'desviacion_estandar': desv_std,
            'asimetria': asimetria,
            'n': self.n
        }

    def interpretar_asimetria(self, asimetria):
        """
        Interpreta el valor de asimetría
        """
        if asimetria > 0.5:
            return "Asimetría positiva (sesgo a la derecha)"
        elif asimetria < -0.5:
            return "Asimetría negativa (sesgo a la izquierda)"
        elif -0.5 <= asimetria <= 0.5 and asimetria != 0:
            if asimetria > 0:
                return "Ligeramente asimétrica positiva"
            else:
                return "Ligeramente asimétrica negativa"
        else:
            return "Distribución simétrica"

    def crear_tabla_frecuencia_no_agrupada(self):
        """
        Crea tabla de frecuencia para datos no agrupados (≤ 5 valores únicos)
        """
        # Contar frecuencias
        valores_unicos, frecuencias = np.unique(self.datos, return_counts=True)

        # Crear DataFrame
        df = pd.DataFrame({
            'x': valores_unicos,
            'f': frecuencias
        })

        # Calcular frecuencia relativa
        df['Fr'] = df['f'] / self.n
        df['Fr%'] = df['Fr'] * 100

        # Calcular frecuencia acumulada
        df['F_Acum'] = df['f'].cumsum()

        # Calcular media
        media = np.sum(df['x'] * df['f']) / self.n

        # Calcular x·f
        df['x·f'] = df['x'] * df['f']

        # Calcular desviaciones
        df['x-μ'] = df['x'] - media
        df['(x-μ)²'] = df['x-μ'] ** 2
        df['f·(x-μ)²'] = df['f'] * df['(x-μ)²']
        df['(x-μ)³'] = df['x-μ'] ** 3
        df['f·(x-μ)³'] = df['f'] * df['(x-μ)³']

        # Calcular totales
        totales = {
            'x': '',
            'f': df['f'].sum(),
            'Fr': df['Fr'].sum(),
            'Fr%': df['Fr%'].sum(),
            'F_Acum': '',
            'x·f': df['x·f'].sum(),
            'x-μ': '',
            '(x-μ)²': '',
            'f·(x-μ)²': df['f·(x-μ)²'].sum(),
            '(x-μ)³': '',
            'f·(x-μ)³': df['f·(x-μ)³'].sum()
        }

        return df, totales, media

    def crear_tabla_frecuencia_agrupada(self, num_clases=None):
        """
        Crea tabla de frecuencia para datos agrupados (> 5 valores únicos)
        Usa la regla de Sturges para determinar el número de clases
        """
        if num_clases is None:
            # Regla de Sturges
            num_clases = int(1 + 3.322 * np.log10(self.n))
            num_clases = max(5, min(num_clases, 15))  # Entre 5 y 15 clases

        # Calcular rango y amplitud de clase
        rango = self.datos.max() - self.datos.min()
        amplitud = math.ceil(rango / num_clases)

        # Crear intervalos
        inicio = self.datos.min()
        intervalos = []
        marcas_clase = []

        for i in range(num_clases):
            limite_inf = inicio + i * amplitud
            limite_sup = inicio + (i + 1) * amplitud
            intervalos.append(f"[{limite_inf}-{limite_sup})")
            marcas_clase.append((limite_inf + limite_sup) / 2)

        # Contar frecuencias por intervalo
        frecuencias = []
        for i in range(num_clases):
            limite_inf = inicio + i * amplitud
            limite_sup = inicio + (i + 1) * amplitud

            if i == num_clases - 1:  # Último intervalo incluye el límite superior
                count = np.sum((self.datos >= limite_inf) & (self.datos <= limite_sup))
            else:
                count = np.sum((self.datos >= limite_inf) & (self.datos < limite_sup))

            frecuencias.append(count)

        # Crear DataFrame
        df = pd.DataFrame({
            'Rango': intervalos,
            'x': marcas_clase,
            'f': frecuencias
        })

        # Calcular frecuencia relativa
        df['Fr'] = df['f'] / self.n
        df['Fr%'] = df['Fr'] * 100

        # Calcular frecuencia acumulada
        df['F_Acum'] = df['f'].cumsum()

        # Calcular media usando marcas de clase
        media = np.sum(df['x'] * df['f']) / self.n

        # Calcular x·f
        df['x·f'] = df['x'] * df['f']

        # Calcular desviaciones
        df['x-μ'] = df['x'] - media
        df['(x-μ)²'] = df['x-μ'] ** 2
        df['f·(x-μ)²'] = df['f'] * df['(x-μ)²']
        df['(x-μ)³'] = df['x-μ'] ** 3
        df['f·(x-μ)³'] = df['f'] * df['(x-μ)³']

        # Calcular totales
        totales = {
            'Rango': '',
            'x': '',
            'f': df['f'].sum(),
            'Fr': df['Fr'].sum(),
            'Fr%': df['Fr%'].sum(),
            'F_Acum': '',
            'x·f': df['x·f'].sum(),
            'x-μ': '',
            '(x-μ)²': '',
            'f·(x-μ)²': df['f·(x-μ)²'].sum(),
            '(x-μ)³': '',
            'f·(x-μ)³': df['f·(x-μ)³'].sum()
        }

        return df, totales, media

    def analizar(self):
        """
        Realiza el análisis completo de los datos
        """
        # Determinar si usar datos agrupados o no
        valores_unicos = len(np.unique(self.datos))

        if valores_unicos <= 5:
            # Datos no agrupados
            tabla, totales, media = self.crear_tabla_frecuencia_no_agrupada()
            tipo = 'no_agrupado'
        else:
            # Datos agrupados
            tabla, totales, media = self.crear_tabla_frecuencia_agrupada()
            tipo = 'agrupado'

        # Calcular estadísticas usando los totales de la tabla
        n = totales['f']
        suma_f_x_mu_cuadrado = totales['f·(x-μ)²']
        suma_f_x_mu_cubo = totales['f·(x-μ)³']

        # Varianza: Σf(x-μ)² / (n-1)
        varianza = suma_f_x_mu_cuadrado / (n - 1)

        # Desviación estándar
        desv_std = np.sqrt(varianza)

        # Asimetría: [Σf(x-μ)³ / n] / σ³
        if desv_std > 0:
            asimetria = (suma_f_x_mu_cubo / n) / (desv_std ** 3)
        else:
            asimetria = 0

        interpretacion = self.interpretar_asimetria(asimetria)

        resultado = {
            'tipo': tipo,
            'tabla': tabla,
            'totales': totales,
            'media': media,
            'varianza': varianza,
            'desviacion_estandar': desv_std,
            'asimetria': asimetria,
            'interpretacion_asimetria': interpretacion,
            'n': n
        }

        return resultado


def leer_datos_txt(ruta_archivo):
    """
    Lee datos numéricos de un archivo .txt separados por comas

    Args:
        ruta_archivo: Ruta al archivo .txt

    Returns:
        Lista de valores numéricos
    """
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as f:
            contenido = f.read()

        # Separar por comas y convertir a números
        datos = []
        valores = contenido.replace('\n', ',').split(',')

        for valor in valores:
            valor = valor.strip()
            if valor:  # Ignorar valores vacíos
                try:
                    datos.append(float(valor))
                except ValueError:
                    raise ValueError(f"El valor '{valor}' no es un número válido")

        if len(datos) == 0:
            raise ValueError("No se encontraron datos numéricos en el archivo")

        return datos

    except Exception as e:
        raise Exception(f"Error al leer el archivo: {str(e)}")
