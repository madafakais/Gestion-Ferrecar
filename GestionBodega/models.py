from django.db import models

# Estas son las 3 sucursales.
# Usar "choices" es la forma más simple de limitar las opciones
# sin tener que crear otra tabla en la base de datos.
SUCURSAL_CHOICES = [
    ('OSORNO', 'Osorno'),
    ('Temuco', 'Temuco'),
    ('Talcahuano', 'Talcahuano'),
    # (Puedes cambiar estas por las sucursales reales si quieres)
]

class Material(models.Model):
    """
    Representa un material de construcción en el inventario.
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Material")
    
    # El SKU (Stock Keeping Unit) es el código único del producto.
    codigo_sku = models.CharField(max_length=50, verbose_name="Código SKU")
    
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    
    # Campo clave 1: La cantidad
    stock = models.IntegerField(default=0, verbose_name="Cantidad en Stock")
    
    # Campo clave 2: A qué sucursal pertenece este stock
    sucursal = models.CharField(
        max_length=50, 
        choices=SUCURSAL_CHOICES, 
        verbose_name="Sucursal"
    )
    
    class Meta:
        # Esto le dice a la BD que no puede haber dos filas
        # con el mismo SKU y la misma SUCURSAL.
        unique_together = ('codigo_sku', 'sucursal')
        verbose_name = "Material"
        verbose_name_plural = "Materiales"
    def __str__(self):
        
        return f"{self.nombre} (SKU: {self.codigo_sku}) - {self.get_sucursal_display()}"