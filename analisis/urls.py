from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cargar/', views.cargar_archivo, name='cargar_archivo'),
    path('resultado/', views.mostrar_resultado, name='mostrar_resultado'),
    path('generar-pdf/', views.generar_pdf, name='generar_pdf'),
    path('generar-docx/', views.generar_docx, name='generar_docx'),
    path('limpiar/', views.limpiar_sesion, name='limpiar_sesion'),
]
