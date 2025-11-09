
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def registro(request):
    if request.method == 'POST':
        # Si el usuario envía el formulario
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # Si es válido, guarda el usuario nuevo en la base de datos
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'¡Cuenta creada exitosamente para {username}!')
            return redirect('login') # Lo mandamos al login
    else:
        # Si es GET, solo muestra el formulario vacío
        form = UserCreationForm()
    
    context = {
        'form': form
    }
    return render(request, 'usuarios/registro.html', context)