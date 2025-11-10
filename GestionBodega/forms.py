from django import forms
from .models import Material, Traspaso, DetalleTraspaso

class MaterialForm(forms.ModelForm):
    """
    Formulario basado en el modelo Material.
    """
    class Meta:
        model = Material  

        fields = [
            'nombre', 
            'codigo_sku', 
            'descripcion', 
            'stock',
            'stock_minimo',
            'sucursal',
            'familia',
            'proveedor_habitual'
        ]
        
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'codigo_sku': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock_minimo': forms.NumberInput(attrs={'class': 'form-control'}),
            'sucursal': forms.Select(attrs={'class': 'form-select'}),
            'familia': forms.Select(attrs={'class': 'form-select'}),
            'proveedor_habitual': forms.Select(attrs={'class': 'form-select'}),
        }

class TraspasoForm(forms.ModelForm):
    """
    Formulario para crear el "encabezado" de un Traspaso.
    """
    class Meta:
        model = Traspaso
        
        fields = [
            'sucursal_origen',
            'sucursal_destino'
        ]
        
        widgets = {
            'sucursal_origen': forms.Select(attrs={'class': 'form-select'}),
            'sucursal_destino': forms.Select(attrs={'class': 'form-select'}),
        }

class DetalleTraspasoForm(forms.ModelForm):
    """
    Formulario para añadir materiales (detalles) a un Traspaso.
    """
    class Meta:
        model = DetalleTraspaso
        
        fields = [
            'material',
            'cantidad'
        ]
        
        widgets = {
            'material': forms.Select(attrs={'class': 'form-select'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control'}),
        }