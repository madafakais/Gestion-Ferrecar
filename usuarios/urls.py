# usuarios/urls.py
from django.urls import path
from . import views # Importa nuestra vista de registro
from django.contrib.auth import views as auth_views # Importa las vistas de Login/Logout de Django

urlpatterns = [
    # URL para nuestra vista de registro
    path('registro/', views.registro, name='registro'),
    
    # URL para la vista de Login (integrada en Django)
    # Le decimos qué template usar
    path('login/', auth_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    
    # URL para la vista de Logout (integrada en Django)
    # Le decimos qué template usar
    path('logout/', auth_views.LogoutView.as_view(template_name='usuarios/logout.html'), name='logout'),
]