from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Count
from django.utils import timezone

from .models import Usuario, Evento, RegistroEvento
from .forms import UsuarioForm, EventoForm, RegistroEventoForm


# ---------------------------------------------------------
# Vistas de Usuarios
# ---------------------------------------------------------
def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'eventos/lista_usuarios.html', {'usuarios': usuarios})


def crear_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario creado exitosamente.')
            return redirect('lista_usuarios')
    else:
        form = UsuarioForm()
    return render(request, 'eventos/formulario.html', {'form': form, 'titulo': 'Crear Usuario'})


# ---------------------------------------------------------
# Vistas de Eventos (CRUD)
# ---------------------------------------------------------
def lista_eventos(request):
    eventos = Evento.objects.all().order_by('fecha')
    return render(request, 'eventos/lista_eventos.html', {'eventos': eventos})


def detalle_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    registros = evento.registros.all()
    total_registros = registros.count()
    return render(request, 'eventos/detalle_evento.html', {
        'evento': evento,
        'registros': registros,
        'total_registros': total_registros,
    })


def crear_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento creado exitosamente.')
            return redirect('lista_eventos')
    else:
        form = EventoForm()
    return render(request, 'eventos/formulario.html', {'form': form, 'titulo': 'Crear Evento'})


def editar_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento actualizado exitosamente.')
            return redirect('detalle_evento', pk=evento.pk)
    else:
        form = EventoForm(instance=evento)
    return render(request, 'eventos/formulario.html', {'form': form, 'titulo': 'Editar Evento'})


def eliminar_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, 'Evento eliminado exitosamente.')
        return redirect('lista_eventos')
    return render(request, 'eventos/confirmar_eliminar.html', {'objeto': evento, 'tipo': 'evento'})


# ---------------------------------------------------------
# Registro de usuarios en eventos
# ---------------------------------------------------------
def registrar_en_evento(request, pk_evento):
    evento = get_object_or_404(Evento, pk=pk_evento)
    if request.method == 'POST':
        form = RegistroEventoForm(request.POST)
        if form.is_valid():
            usuario = form.cleaned_data['usuario']
            evento_sel = form.cleaned_data['evento']
            # Evitar registros duplicados
            if RegistroEvento.objects.filter(usuario=usuario, evento=evento_sel).exists():
                messages.warning(request, 'El usuario ya está registrado en este evento.')
            else:
                form.save()
                messages.success(request, 'Registro realizado exitosamente.')
            return redirect('detalle_evento', pk=pk_evento)
    else:
        form = RegistroEventoForm(initial={'evento': evento})
    return render(request, 'eventos/formulario.html', {
        'form': form,
        'titulo': f'Registrarse en {evento.titulo}',
    })


# ---------------------------------------------------------
# Consultas avanzadas
# ---------------------------------------------------------
def consulta_usuarios_por_evento(request, pk_evento):
    """
    Consulta: ¿Cuántos usuarios están registrados en un evento específico?
    """
    evento = get_object_or_404(Evento, pk=pk_evento)
    total = RegistroEvento.objects.filter(evento=evento).count()
    usuarios = Usuario.objects.filter(registros__evento=evento)
    return render(request, 'eventos/consulta_usuarios_por_evento.html', {
        'evento': evento,
        'total': total,
        'usuarios': usuarios,
    })


def consulta_eventos_del_mes(request):
    """
    Consulta: ¿Cuántos eventos se están llevando a cabo este mes?
    """
    hoy = timezone.now()
    eventos_mes = Evento.objects.filter(
        fecha__year=hoy.year,
        fecha__month=hoy.month,
    )
    total = eventos_mes.count()
    return render(request, 'eventos/consulta_eventos_del_mes.html', {
        'eventos_mes': eventos_mes,
        'total': total,
        'mes': hoy.strftime('%B %Y'),
    })


def consulta_usuarios_mas_activos(request):
    """
    Consulta: ¿Quiénes son los usuarios más activos en términos de participación?
    Usa annotate() para contar registros por usuario.
    """
    usuarios_activos = Usuario.objects.annotate(
        total_participaciones=Count('registros')
    ).order_by('-total_participaciones')
    return render(request, 'eventos/consulta_usuarios_mas_activos.html', {
        'usuarios_activos': usuarios_activos,
    })


def consulta_eventos_por_organizador(request, pk_usuario):
    """
    Consulta: ¿Cuántos eventos ha organizado un usuario en particular?
    """
    organizador = get_object_or_404(Usuario, pk=pk_usuario)
    eventos = Evento.objects.filter(organizador=organizador)
    total = eventos.count()
    return render(request, 'eventos/consulta_eventos_por_organizador.html', {
        'organizador': organizador,
        'eventos': eventos,
        'total': total,
    })
