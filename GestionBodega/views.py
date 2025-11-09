
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .models import Material  # Importa el modelo
from .forms import MaterialForm  # Importa el formulario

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
    # Actualizado para usar la nueva carpeta de templates:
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
            return redirect('inicio')
    else:
        form = MaterialForm()

    context = {
        'form': form
    }
    # Actualizado para usar la nueva carpeta de templates:
    return render(request, 'GestionBodega/agregar_material.html', context)

@permission_required('GestionBodega.change_material', login_url='login')
def modificar_material(request, id):
    """
    Vista para modificar un material existente (GET y POST).
    """
    # Busca el material por su 'id' o devuelve un error 404
    material = get_object_or_404(Material, id=id)

    if request.method == 'POST':
        # 'instance=material' le dice al formulario que "rellene"
        # los datos de este material en lugar de crear uno nuevo.
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        # Muestra el formulario con los datos actuales
        form = MaterialForm(instance=material)

    context = {
        'form': form,
        'material': material 
    }
    # Actualizado para usar la nueva carpeta de templates:
    return render(request, 'GestionBodega/modificar_material.html', context)

@permission_required('GestionBodega.delete_material', login_url='login')
def eliminar_material(request, id):
    """
    Vista para eliminar un material, con confirmación (GET y POST).
    """
    material = get_object_or_404(Material, id=id)

    if request.method == 'POST':
        # Si el usuario confirma (POST), lo borra
        material.delete()
        return redirect('inicio')

    # Si es GET, solo muestra la página de confirmación
    context = {
        'material': material
    }
    # Actualizado para usar la nueva carpeta de templates:
    return render(request, 'GestionBodega/eliminar_material.html', context)