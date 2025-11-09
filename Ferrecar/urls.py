# Ferrecar/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    
    path('', include('GestionBodega.urls')),
    
    
    path('usuarios/', include('usuarios.urls')),
]