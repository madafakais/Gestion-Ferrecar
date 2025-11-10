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
    class Meta:
        model = Traspaso
        # 'responsable' y 'fecha' se manejan automáticamente
        fields = [
            'material', 
            'cantidad', 
            'sucursal_origen', 
            'sucursal_destino'
        ]
        widgets = {
            'material': forms.Select(attrs={'class': 'form-select'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control'}),
            'sucursal_origen': forms.Select(attrs={'class': 'form-select'}),
            'sucursal_destino': forms.Select(attrs={'class': 'form-select'}),
        }
    
    # Aquí puedes añadir validaciones (ej: que la cantidad no sea mayor al stock)
    def clean_cantidad(self):
        cantidad = self.cleaned_data.get('cantidad')
        material = self.cleaned_data.get('material')
        sucursal_origen = self.cleaned_data.get('sucursal_origen')
        
        if material and sucursal_origen:
            # Lógica para verificar el stock en la sucursal de origen
            # (Necesitarás ajustar esto según tu modelo Material)
            if cantidad > material.stock:
                 raise forms.ValidationError(
                     f"No hay stock suficiente. Stock actual en {sucursal_origen}: {material.stock}"
                 )
        return cantidad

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
