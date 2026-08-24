from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from .models import Servicio, Proyecto, Cliente, TransaccionFinanciera, DocumentoCorporativo, Tarea, MiembroEquipo 
from django.utils import timezone
from django.contrib.auth import authenticate, login as auth_login

# Vista principal de la web pública (index)
def lista_servicios(request):
    servicios = Servicio.objects.all()
    return render(request, 'servicios/index.html', {'servicios': servicios})

# Vista principal del panel de la intranet
@login_required
def intranet_view(request):
    return redirect('planificacion')

# Vista del tablero Kanban de Planificación
@login_required
def planificacion_view(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion', '')
        proyecto_id = request.POST.get('proyecto')
        estado = request.POST.get('estado', 'todo')
        prioridad = request.POST.get('prioridad', 'medium')
        
        proyecto = Proyecto.objects.filter(id=proyecto_id).first() if proyecto_id else None
        
        Tarea.objects.create(
            titulo=titulo,
            descripcion=descripcion,
            proyecto=proyecto,
            estado=estado,
            prioridad=prioridad
        )
        return redirect('planificacion')

    context = {
        'tareas_todo': Tarea.objects.filter(estado='todo'),
        'tareas_desarrollo': Tarea.objects.filter(estado='desarrollo'),
        'tareas_revision': Tarea.objects.filter(estado='revision'),
        'tareas_pausado': Tarea.objects.filter(estado='pausado'),
        'tareas_finalizado': Tarea.objects.filter(estado='finalizado'),
        'proyectos': Proyecto.objects.all(),
    }
    return render(request, 'servicios/planificacion.html', context)

@login_required
def mover_tarea(request, tarea_id, nuevo_estado):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    estados_validos = ['todo', 'desarrollo', 'revision', 'pausado', 'finalizado']
    
    if nuevo_estado in estados_validos:
        tarea.estado = nuevo_estado
        tarea.save()
        
        if nuevo_estado == 'finalizado' and tarea.proyecto:
            tarea.proyecto.estado = 'entregado'
            tarea.proyecto.save()
            
    return redirect('planificacion')

@login_required
def eliminar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.delete()
    return redirect('planificacion')

# --- Gestor de Servicios ---
@login_required
def gestor_servicios_view(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        precio = request.POST.get('precio', 0.00)
        
        Servicio.objects.create(
            titulo=titulo,
            descripcion=descripcion,
            precio=precio
        )
        return redirect('gestor_servicios')

    servicios = Servicio.objects.all()
    return render(request, 'servicios/gestor_servicios.html', {'servicios': servicios})

@login_required
def editar_servicio(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id)
    if request.method == 'POST':
        servicio.titulo = request.POST.get('titulo')
        servicio.descripcion = request.POST.get('descripcion')
        servicio.precio = request.POST.get('precio', 0.00)
        servicio.save()
        return redirect('gestor_servicios')
    return redirect('gestor_servicios')

@login_required
def eliminar_servicio(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id)
    servicio.delete()
    return redirect('gestor_servicios')

# --- Gestor de Proyectos ---
@login_required
def gestor_proyectos_view(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        cliente_id = request.POST.get('cliente')
        servicio_id = request.POST.get('servicio')
        fecha_inicio = request.POST.get('fecha_inicio') or None
        fecha_termino = request.POST.get('fecha_termino') or None
        presupuesto = request.POST.get('presupuesto') or 0
        estado = request.POST.get('estado', 'en_curso')
        requerimientos = request.POST.get('requerimientos', '')
        
        cliente = Cliente.objects.filter(id=cliente_id).first() if cliente_id else None
        servicio = Servicio.objects.filter(id=servicio_id).first() if servicio_id else None
        
        Proyecto.objects.create(
            nombre=nombre,
            cliente=cliente,
            servicio=servicio,
            fecha_inicio=fecha_inicio,
            fecha_termino=fecha_termino,
            presupuesto=presupuesto,
            estado=estado,
            requerimientos=requerimientos,
            responsable=request.user
        )
        return redirect('gestor_proyectos')

    context = {
        'proyectos': Proyecto.objects.all(),
        'clientes': Cliente.objects.all(),
        'servicios': Servicio.objects.all(),
    }
    return render(request, 'servicios/gestor_proyectos.html', context)

@login_required
def editar_proyecto(request, proyecto_id):
    proyecto = get_object_or_404(Proyecto, id=proyecto_id)
    if request.method == 'POST':
        cliente_id = request.POST.get('cliente')
        servicio_id = request.POST.get('servicio')
        
        proyecto.nombre = request.POST.get('nombre')
        proyecto.cliente = Cliente.objects.filter(id=cliente_id).first() if cliente_id else proyecto.cliente
        proyecto.servicio = Servicio.objects.filter(id=servicio_id).first() if servicio_id else None
        proyecto.requerimientos = request.POST.get('requerimientos', '')
        proyecto.presupuesto = request.POST.get('presupuesto', 0.00)
        proyecto.estado = request.POST.get('estado', 'en_curso')
        proyecto.fecha_inicio = request.POST.get('fecha_inicio') or None
        proyecto.fecha_termino = request.POST.get('fecha_termino') or None
        proyecto.responsable = request.user
        proyecto.save()
        
        return redirect('gestor_proyectos')
    return redirect('gestor_proyectos')

@login_required
def eliminar_proyecto(request, proyecto_id):
    proyecto = get_object_or_404(Proyecto, id=proyecto_id)
    proyecto.delete()
    return redirect('gestor_proyectos')

# --- Gestor de Clientes ---
@login_required
def gestor_clientes_view(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        empresa = request.POST.get('empresa')
        rut = request.POST.get('rut')
        correo = request.POST.get('correo')
        telefono = request.POST.get('telefono')
        
        Cliente.objects.create(
            nombre=nombre,
            empresa=empresa,
            rut=rut,
            correo=correo,
            telefono=telefono
        )
        return redirect('gestor_clientes')

    clientes = Cliente.objects.all()
    return render(request, 'servicios/gestor_clientes.html', {'clientes': clientes})

@login_required
def editar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.empresa = request.POST.get('empresa')
        cliente.rut = request.POST.get('rut')
        cliente.correo = request.POST.get('correo')
        cliente.telefono = request.POST.get('telefono')
        cliente.save()
        return redirect('gestor_clientes')
    return redirect('gestor_clientes')

@login_required
def eliminar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    cliente.delete()
    return redirect('gestor_clientes')

# --- Gestor de Finanzas ---
@login_required
def gestor_finanzas_view(request):
    if request.method == 'POST':
        concepto = request.POST.get('concepto')
        tipo = request.POST.get('tipo', 'ingreso')
        monto = request.POST.get('monto', 0)
        categoria = request.POST.get('categoria', 'General')
        estado = request.POST.get('estado', 'pagado')
        fecha = request.POST.get('fecha') or timezone.now().date()
        
        TransaccionFinanciera.objects.create(
            concepto=concepto,
            tipo=tipo,
            monto=monto,
            categoria=categoria,
            estado=estado,
            fecha=fecha
        )
        return redirect('gestor_finanzas')

    transacciones = TransaccionFinanciera.objects.all().order_by('-fecha')
    
    ingresos_totales = sum(t.monto for t in transacciones if t.tipo == 'ingreso' and t.estado == 'pagado')
    ingresos_pendientes = sum(t.monto for t in transacciones if t.tipo == 'ingreso' and t.estado == 'pendiente')
    gastos_operativos = sum(t.monto for t in transacciones if t.tipo in ['egreso_operativo', 'egreso_personal', 'impuesto'] and t.estado == 'pagado')
    
    utilidad_neta = ingresos_totales - gastos_operativos
    margen_neto = (utilidad_neta / ingresos_totales * 100) if ingresos_totales > 0 else 0

    context = {
        'transacciones': transacciones,
        'ingresos_totales': ingresos_totales,
        'ingresos_pendientes': ingresos_pendientes,
        'gastos_operativos': gastos_operativos,
        'utilidad_neta': utilidad_neta,
        'margen_neto': margen_neto,
        'clientes': Cliente.objects.all(),
        'proyectos': Proyecto.objects.all(),
    }
    return render(request, 'servicios/gestor_finanzas.html', context)

@login_required
def eliminar_transaccion(request, transaccion_id):
    transaccion = get_object_or_404(TransaccionFinanciera, id=transaccion_id)
    transaccion.delete()
    return redirect('gestor_finanzas')

# --- Gestor de Documentos ---
@login_required
def gestor_documentos_view(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        tipo = request.POST.get('tipo', 'cotizacion')
        cliente_id = request.POST.get('cliente')
        proyecto_id = request.POST.get('proyecto')
        contenido = request.POST.get('contenido')
        archivo = request.FILES.get('archivo_adjunto')
        
        cliente = Cliente.objects.filter(id=cliente_id).first() if cliente_id else None
        proyecto = Proyecto.objects.filter(id=proyecto_id).first() if proyecto_id else None
        
        DocumentoCorporativo.objects.create(
            titulo=titulo,
            tipo=tipo,
            cliente=cliente,
            proyecto=proyecto,
            contenido=contenido,
            archivo_adjunto=archivo
        )
        return redirect('gestor_documentos')

    documentos = DocumentoCorporativo.objects.all().order_by('-creado_en')
    context = {
        'documentos': documentos,
        'clientes': Cliente.objects.all(),
        'proyectos': Proyecto.objects.all(),
    }
    return render(request, 'servicios/gestor_documentos.html', context)

@login_required
def eliminar_documento(request, documento_id):
    documento = get_object_or_404(DocumentoCorporativo, id=documento_id)
    documento.delete()
    return redirect('gestor_documentos')

# --- Gestor de Equipo (Usuarios del Sistema) ---
@login_required
def gestor_equipo(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        apellido_paterno = request.POST.get('apellido_paterno', '').strip()
        apellido_materno = request.POST.get('apellido_materno', '').strip()
        correo = request.POST.get('correo')
        profesion = request.POST.get('profesion')
        telefono = request.POST.get('telefono')
        
        if nombre and apellido_paterno:
            username = f"{nombre[0]}{apellido_paterno}".lower()
        else:
            username = correo.split('@')[0] if correo else "usuario"
            
        base_username = username
        counter = 1
        while User.objects.filter(username=username).exists():
            username = f"{base_username}{counter}"
            counter += 1

        user = User.objects.create(
            username=username,
            email=correo,
            first_name=nombre,
            last_name=f"{apellido_paterno} {apellido_materno}".strip(),
            password=make_password('1234'),
            is_active=True
        )
        
        MiembroEquipo.objects.create(
            user=user,
            nombre=f"{nombre} {apellido_paterno} {apellido_materno}".strip(),
            profesion=profesion,
            telefono=telefono,
            correo=correo
        )
        return redirect('gestor_equipo')

    context = {
        'usuarios': User.objects.all(),
    }
    return render(request, 'servicios/equipo.html', context)

@login_required
def editar_miembro(request, miembro_id):
    usuario = get_object_or_404(User, id=miembro_id)
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        apellido_paterno = request.POST.get('apellido_paterno', '').strip()
        apellido_materno = request.POST.get('apellido_materno', '').strip()
        correo = request.POST.get('correo')
        profesion = request.POST.get('profesion')
        telefono = request.POST.get('telefono')
        estado = request.POST.get('estado')
        
        usuario.first_name = nombre
        usuario.last_name = f"{apellido_paterno} {apellido_materno}".strip()
        usuario.email = correo
        
        # Blindaje: Si es el superusuario (admin), forzamos a que su cuenta permanezca activa siempre
        if usuario.is_superuser:
            usuario.is_active = True
        else:
            usuario.is_active = True if estado == 'activo' else False
            
        usuario.save()
        
        miembro, created = MiembroEquipo.objects.get_or_create(user=usuario)
        miembro.nombre = f"{nombre} {apellido_paterno} {apellido_materno}".strip()
        miembro.profesion = profesion
        miembro.telefono = telefono
        miembro.correo = correo
        miembro.save()
        
    return redirect('gestor_equipo')

def login_custom_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_active:
                auth_login(request, user)
                return redirect('intranet')
            else:
                error_msg = "Tu cuenta se encuentra inactiva."
        else:
            error_msg = "Usuario o contraseña incorrectos."
            
        return render(request, 'servicios/index.html', {'error_login': error_msg})
        
    return redirect('index')

@login_required
def actualizar_mi_perfil(request):
    if request.method == 'POST':
        correo = request.POST.get('mi_correo')
        telefono = request.POST.get('mi_telefono')
        profesion = request.POST.get('mi_profesion')
        imagen = request.FILES.get('mi_imagen')
        
        # Actualizar datos del usuario de Django
        request.user.email = correo
        request.user.save()
        
        # Actualizar o crear los datos del perfil (MiembroEquipo)
        miembro, created = MiembroEquipo.objects.get_or_create(user=request.user)
        miembro.correo = correo
        miembro.telefono = telefono
        miembro.profesion = profesion
        if imagen:
            miembro.imagen = imagen
        miembro.save()
        
    # CORREGIDO: Usando request.META.get correctamente
    return redirect(request.META.get('HTTP_REFERER', 'intranet'))