from django.db import models
from django.contrib.auth.models import User

# --- Modelos Base (Tablas de soporte) ---

class Sucursal(models.Model):
    """ 
    Almacena las sucursales o bodegas de la empresa. 
    """
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre de Sucursal")

    class Meta:
        verbose_name = "Sucursal"
        verbose_name_plural = "Sucursales"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

class Familia(models.Model):
    """ 
    Agrupa materiales por familia (Ej: Herramientas, Pinturas, Maderas). 
    """
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre de Familia")

    class Meta:
        verbose_name = "Familia"
        verbose_name_plural = "Familias"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

class Proveedor(models.Model):
    """ 
    Datos de los proveedores que entregan materiales. 
    """
    nombre = models.CharField(max_length=150, verbose_name="Nombre Proveedor")
    rut = models.CharField(max_length=12, blank=True, null=True, verbose_name="RUT")
    telefono = models.CharField(max_length=15, blank=True, null=True, verbose_name="Teléfono")
    email = models.EmailField(max_length=100, blank=True, null=True, verbose_name="Email")

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

# --- Modelo Principal (El Inventario) ---

class Material(models.Model):
    """
    Representa un material de construcción único en una sucursal específica.
    """
    sucursal = models.ForeignKey(
        Sucursal, 
        on_delete=models.PROTECT, # Evita borrar una sucursal si tiene stock
        verbose_name="Sucursal"
    )
    familia = models.ForeignKey(
        Familia, 
        on_delete=models.SET_NULL, # Si borran la familia, el material queda "Sin Familia"
        verbose_name="Familia",
        null=True, 
        blank=True
    )
    proveedor_habitual = models.ForeignKey(
        Proveedor,
        on_delete=models.SET_NULL, # Si borran el proveedor, no se borra el material
        verbose_name="Proveedor Habitual",
        null=True,
        blank=True
    )
    
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Material")
    codigo_sku = models.CharField(max_length=50, verbose_name="Código SKU")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    stock = models.IntegerField(default=0, verbose_name="Cantidad en Stock")
    stock_minimo = models.IntegerField(default=5, verbose_name="Stock Mínimo")
    
    class Meta:
        # Regla de negocio: No puede haber dos materiales con el mismo SKU en la MISMA sucursal
        unique_together = ('codigo_sku', 'sucursal')
        verbose_name = "Material"
        verbose_name_plural = "Materiales"
        ordering = ['sucursal', 'nombre']

    def __str__(self):
        return f"{self.nombre} (SKU: {self.codigo_sku}) - {self.sucursal.nombre}"

# --- Modelos de Movimiento (El Traspaso) ---

class Traspaso(models.Model):
    """
    El "encabezado" de un movimiento de inventario entre sucursales.
    """
    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('EN_TRANSITO', 'En Tránsito'),
        ('RECIBIDO', 'Recibido'),
        ('CANCELADO', 'Cancelado'),
    ]

    sucursal_origen = models.ForeignKey(
        Sucursal, 
        on_delete=models.PROTECT,
        related_name="traspasos_salientes", 
        verbose_name="Sucursal Origen"
    )
    sucursal_destino = models.ForeignKey(
        Sucursal, 
        on_delete=models.PROTECT,
        related_name="traspasos_entrantes",
        verbose_name="Sucursal Destino"
    )
    solicitado_por = models.ForeignKey(
        User,
        on_delete=models.PROTECT, 
        verbose_name="Solicitado por"
    )
    estado = models.CharField(
        max_length=20, 
        choices=ESTADO_CHOICES, 
        default='PENDIENTE',
        verbose_name="Estado"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha Creación")
    
    class Meta:
        verbose_name = "Traspaso"
        verbose_name_plural = "Traspasos"
        ordering = ['-fecha_creacion'] # Muestra los más nuevos primero

    def __str__(self):
        return f"Traspaso #{self.id} de {self.sucursal_origen} a {self.sucursal_destino}"


class DetalleTraspaso(models.Model):
    """
    Las "líneas" o productos específicos y sus cantidades
    dentro de un Traspaso.
    """
    traspaso = models.ForeignKey(
        Traspaso,
        on_delete=models.CASCADE, # Si se borra el traspaso, se borran sus líneas
        related_name="detalles", 
        verbose_name="Traspaso"
    )
    material = models.ForeignKey(
        Material,
        on_delete=models.PROTECT, # No borrar un material si está en un traspaso
        verbose_name="Material"
    )
    cantidad = models.IntegerField(verbose_name="Cantidad a traspasar")
    
    class Meta:
        verbose_name = "Detalle de Traspaso"
        verbose_name_plural = "Detalles de Traspaso"

    def __str__(self):
        return f"{self.cantidad} x {self.material.nombre} (Traspaso #{self.traspaso.id})"