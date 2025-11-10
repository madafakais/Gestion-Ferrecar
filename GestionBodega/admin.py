# GestionBodega/admin.py
from django.contrib import admin
from .models import (
    Material, 
    Sucursal, 
    Familia, 
    Proveedor, 
    Traspaso, 
    DetalleTraspaso
)

# Registramos todos los modelos para que aparezcan en el admin
admin.site.register(Material)
admin.site.register(Sucursal)
admin.site.register(Familia)
admin.site.register(Proveedor)
admin.site.register(Traspaso)
admin.site.register(DetalleTraspaso) 