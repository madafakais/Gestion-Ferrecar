# GestionBodega/admin.py
from django.contrib import admin
from .models import Material  # 1. Importa tu modelo

# Register your models here.

# 2. Registra el modelo para que aparezca en el admin
admin.site.register(Material)