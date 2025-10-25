"""
Script de configuración e instalación del sistema
"""
import os
import sys
import subprocess


def ejecutar_comando(comando, descripcion):
    """Ejecuta un comando y muestra el resultado"""
    print(f"\n{'='*60}")
    print(f">>> {descripcion}")
    print(f"{'='*60}")

    try:
        resultado = subprocess.run(
            comando,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(resultado.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e.stderr}")
        return False


def main():
    """Función principal de configuración"""
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║   SISTEMA DE ANÁLISIS ESTADÍSTICO - INSTALACIÓN          ║
    ╚═══════════════════════════════════════════════════════════╝
    """)

    # Verificar Python
    print(f"Python version: {sys.version}")

    # Instalar dependencias
    print("\n1. Instalando dependencias...")
    if not ejecutar_comando("pip install -r requirements.txt", "Instalando paquetes"):
        print("Error al instalar dependencias. Verifica tu conexión a internet.")
        return

    # Crear migraciones
    print("\n2. Creando migraciones de base de datos...")
    ejecutar_comando("python manage.py makemigrations", "Creando migraciones")

    # Aplicar migraciones
    print("\n3. Aplicando migraciones...")
    ejecutar_comando("python manage.py migrate", "Aplicando migraciones")

    # Crear directorios necesarios
    print("\n4. Creando directorios...")
    os.makedirs("media/temp", exist_ok=True)
    os.makedirs("media/reportes", exist_ok=True)
    os.makedirs("media/archivos", exist_ok=True)
    print("✓ Directorios creados")

    print("""

    ╔═══════════════════════════════════════════════════════════╗
    ║           ¡INSTALACIÓN COMPLETADA EXITOSAMENTE!          ║
    ╚═══════════════════════════════════════════════════════════╝

    Para iniciar el servidor de desarrollo, ejecuta:

        python manage.py runserver

    Luego abre tu navegador en:

        http://127.0.0.1:8000/

    Para crear un usuario administrador (opcional):

        python manage.py createsuperuser

    ¡Disfruta del sistema de análisis estadístico!
    """)


if __name__ == "__main__":
    main()
