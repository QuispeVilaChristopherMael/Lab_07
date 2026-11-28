from django.urls import path
from . import views

app_name = 'eventos'

urlpatterns = [
    # Usuarios
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('usuarios/crear/', views.crear_usuario, name='crear_usuario'),

    # Eventos (CRUD)
    path('', views.lista_eventos, name='lista_eventos'),
    path('eventos/crear/', views.crear_evento, name='crear_evento'),
    path('eventos/<int:pk>/', views.detalle_evento, name='detalle_evento'),
    path('eventos/<int:pk>/editar/', views.editar_evento, name='editar_evento'),
    path('eventos/<int:pk>/eliminar/', views.eliminar_evento, name='eliminar_evento'),

    # Inscripción en eventos
    path('eventos/<int:pk_evento>/registrarse/', views.registrar_en_evento, name='registrar_en_evento'),

    # Consultas avanzadas
    path('consultas/usuarios-por-evento/<int:pk_evento>/',
         views.consulta_usuarios_por_evento, name='usuarios_por_evento'),
    path('consultas/eventos-del-mes/',
         views.consulta_eventos_del_mes, name='eventos_del_mes'),
    path('consultas/usuarios-mas-activos/',
         views.consulta_usuarios_mas_activos, name='usuarios_mas_activos'),
    path('consultas/eventos-por-organizador/<int:pk_usuario>/',
         views.consulta_eventos_por_organizador, name='eventos_por_organizador'),
]
