from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from .views import (
    lista_servicios, 
    intranet_view, 
    planificacion_view, 
    mover_tarea, 
    eliminar_tarea,
    gestor_servicios_view,
    editar_servicio,
    eliminar_servicio,
    gestor_proyectos_view,
    editar_proyecto,
    eliminar_proyecto,
    gestor_clientes_view,
    editar_cliente,
    eliminar_cliente,
    gestor_finanzas_view,   
    eliminar_transaccion,
    gestor_documentos_view,
    eliminar_documento,
    gestor_equipo,     
    editar_miembro,
    login_custom_view,
    actualizar_mi_perfil
)

urlpatterns = [
    # Inicio público
    path('', lista_servicios, name='index'),
    
    # Autenticación personalizada
    path('accounts/login/', login_custom_view, name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('intranet/perfil/actualizar/', actualizar_mi_perfil, name='actualizar_mi_perfil'),

    # Panel Intranet
    path('intranet/', intranet_view, name='intranet'),
    
    # Módulo de Planificación (Kanban)
    path('intranet/planificacion/', planificacion_view, name='planificacion'),
    path('intranet/planificacion/mover/<int:tarea_id>/<str:nuevo_estado>/', mover_tarea, name='mover_tarea'),
    path('intranet/planificacion/eliminar/<int:tarea_id>/', eliminar_tarea, name='eliminar_tarea'),
    
    # Gestor de Servicios
    path('intranet/servicios/', gestor_servicios_view, name='gestor_servicios'),
    path('intranet/servicios/editar/<int:servicio_id>/', editar_servicio, name='editar_servicio'),
    path('intranet/servicios/eliminar/<int:servicio_id>/', eliminar_servicio, name='eliminar_servicio'),
    
    # Gestor de Proyectos
    path('intranet/proyectos/', gestor_proyectos_view, name='gestor_proyectos'),
    path('intranet/proyectos/editar/<int:proyecto_id>/', editar_proyecto, name='editar_proyecto'),
    path('intranet/proyectos/eliminar/<int:proyecto_id>/', eliminar_proyecto, name='eliminar_proyecto'),

    # Gestor de Clientes
    path('intranet/clientes/', gestor_clientes_view, name='gestor_clientes'),
    path('intranet/clientes/editar/<int:cliente_id>/', editar_cliente, name='editar_cliente'),
    path('intranet/clientes/eliminar/<int:cliente_id>/', eliminar_cliente, name='eliminar_cliente'),

    # Gestor de Finanzas
    path('intranet/finanzas/', gestor_finanzas_view, name='gestor_finanzas'),
    path('intranet/finanzas/eliminar/<int:transaccion_id>/', eliminar_transaccion, name='eliminar_transaccion'),

    # Gestor de Documentos
    path('intranet/documentos/', gestor_documentos_view, name='gestor_documentos'),
    path('intranet/documentos/eliminar/<int:documento_id>/', eliminar_documento, name='eliminar_documento'),

    # Gestor de Equipo
    path('intranet/equipo/', gestor_equipo, name='gestor_equipo'),
    path('intranet/equipo/editar/<int:miembro_id>/', editar_miembro, name='editar_miembro'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)