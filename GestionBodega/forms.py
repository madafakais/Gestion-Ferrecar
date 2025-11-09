
from django import forms
from .models import Material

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
            'sucursal'
        ]
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'codigo_sku': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'sucursal': forms.Select(attrs={'class': 'form-select'}),
        }