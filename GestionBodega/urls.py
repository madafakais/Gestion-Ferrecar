
from django.urls import path
from . import views # Importa las vistas de la aplicación GestionBodega

# Define las rutas URL para la aplicación GestionBodega
urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('agregar/', views.agregar_material, name='agregar_material'),
    path('modificar/<int:id>/', views.modificar_material, name='modificar_material'),
    path('eliminar/<int:id>/', views.eliminar_material, name='eliminar_material'),
    path('traspaso/crear/', views.crear_traspaso, name='crear_traspaso'),
    path('traspaso/<int:id_traspaso>/', views.detalle_traspaso, name='detalle_traspaso'),
    path('traspasos/', views.lista_traspasos, name='lista_traspasos'),
]