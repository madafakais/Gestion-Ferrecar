from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages 

from .models import Material, Traspaso, DetalleTraspaso
from .forms import MaterialForm, TraspasoForm, DetalleTraspasoForm

# Create your views here.
@login_required
def inicio(request):
    """
    Vista para la página principal.
    Muestra la lista de todos los materiales en el inventario.
    """
    materiales = Material.objects.all() 
    context = {
        'materiales': materiales
    } 
    return render(request, 'GestionBodega/inicio.html', context)

@permission_required('GestionBodega.add_material', login_url='login')
def agregar_material(request):
    """
    Vista para agregar un nuevo material (GET y POST).
    """
    if request.method == 'POST':
        form = MaterialForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Material agregado exitosamente.')
            return redirect('inicio')
    else:
        form = MaterialForm()

    context = {
        'form': form
    }
    return render(request, 'GestionBodega/agregar_material.html', context)

@permission_required('GestionBodega.change_material', login_url='login')
def modificar_material(request, id):
    """
    Vista para modificar un material existente (GET y POST).
    """
    material = get_object_or_404(Material, id=id)

    if request.method == 'POST':
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            messages.success(request, 'Material modificado exitosamente.')
            return redirect('inicio')
    else:
        form = MaterialForm(instance=material)

    context = {
        'form': form,
        'material': material 
    }
    return render(request, 'GestionBodega/modificar_material.html', context)

@permission_required('GestionBodega.delete_material', login_url='login')
def eliminar_material(request, id):
    """
    Vista para eliminar un material, con confirmación (GET y POST).
    """
    material = get_object_or_404(Material, id=id)

    if request.method == 'POST':
        material.delete()
        messages.success(request, 'Material eliminado.')
        return redirect('inicio')

    context = {
        'material': material
    }
    return render(request, 'GestionBodega/eliminar_material.html', context)


@permission_required('GestionBodega.add_traspaso', login_url='login')
def crear_traspaso(request):
    """
    Vista para crear el "encabezado" de un Traspaso (Paso 1).
    """
    if request.method == 'POST':
        form = TraspasoForm(request.POST)
        if form.is_valid():
            traspaso = form.save(commit=False)
            
            # Validación para que origen y destino no sean iguales
            if traspaso.sucursal_origen == traspaso.sucursal_destino:
                messages.error(request, 'La sucursal de origen y destino no pueden ser la misma.')
            else:
                traspaso.solicitado_por = request.user
                traspaso.save()
                messages.success(request, f'Traspaso #{traspaso.id} creado. Ahora añada materiales.')
                return redirect('detalle_traspaso', id_traspaso=traspaso.id) 
            
    else:
        form = TraspasoForm()

    context = {
        'form': form
    }
    return render(request, 'GestionBodega/crear_traspaso.html', context)

@permission_required('GestionBodega.add_detalletraspaso', login_url='login')
def detalle_traspaso(request, id_traspaso):
    """
    Vista para añadir materiales (detalles) a un traspaso (Paso 2).
    """
    traspaso = get_object_or_404(Traspaso, id=id_traspaso)
    detalles = DetalleTraspaso.objects.filter(traspaso=traspaso)

    if request.method == 'POST':
        form = DetalleTraspasoForm(request.POST)
        if form.is_valid():
            
            material_form = form.cleaned_data['material']
            cantidad_form = form.cleaned_data['cantidad']
            
            
            # Obtenemos el material de la base de datos (el de la sucursal origen)
            material_en_stock = get_object_or_404(Material, id=material_form.id, sucursal=traspaso.sucursal_origen)

            # Validamos si la cantidad pedida es válida
            if cantidad_form <= 0:
                messages.error(request, 'La cantidad debe ser mayor a cero.')
                
            elif material_en_stock.stock < cantidad_form:
                # Si no hay stock, mostramos un error
                messages.error(
                    request, 
                    f'No hay stock suficiente. Stock actual: {material_en_stock.stock} unidades.'
                )
            else:

                
                # Restamos el stock del material en la sucursal de ORIGEN
                material_en_stock.stock = material_en_stock.stock - cantidad_form
                material_en_stock.save()
                
                # Creamos el registro del detalle
                detalle = form.save(commit=False)
                detalle.traspaso = traspaso 
                detalle.save()
                
                messages.success(
                    request, 
                    f'Se añadieron {cantidad_form} x {material_en_stock.nombre} al traspaso.'
                )
                
            
            # Recargamos la misma página para seguir añadiendo
            return redirect('detalle_traspaso', id_traspaso=traspaso.id)
    else:
        form = DetalleTraspasoForm()
        form.fields['material'].queryset = Material.objects.filter(
            sucursal=traspaso.sucursal_origen,
            stock__gt=0 
        ).order_by('nombre')

    context = {
        'form': form,
        'traspaso': traspaso,
        'detalles': detalles
    }
    return render(request, 'GestionBodega/detalle_traspaso.html', context)
@login_required
def lista_traspasos(request):
    """
    Vista para listar todos los traspasos (Pendientes, En Tránsito, Recibidos).
    """
    # Obtenemos todos los traspasos, ordenados por los más nuevos primero
    traspasos = Traspaso.objects.all().order_by('-fecha_creacion')
    
    context = {
        'traspasos': traspasos
    }
    return render(request, 'GestionBodega/lista_traspasos.html', context)