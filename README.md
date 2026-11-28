# LAB_08 - Sistema de Gestión de Eventos (Django ORM)

Proyecto desarrollado para el **Laboratorio 7: ORM en Django** del curso *Desarrollo de Aplicaciones Web* (Tecsup).  
Es el caso integrador de la **Actividad 3 / Tarea**: Sistema de gestión de eventos.

---

## 📋 Descripción

Sistema web que permite a los usuarios crear, administrar y registrarse en eventos. Incluye modelos de datos para **Usuarios**, **Eventos** y **Registros de Eventos**, con relaciones apropiadas entre ellos, operaciones CRUD completas, consultas avanzadas con Django ORM, vistas y formularios para interactuar a través de una interfaz web.

---

## 🗂️ Estructura del proyecto

```
LAB_08/
├── README.md
├── requirements.txt
├── manage.py
├── gestion_eventos/          # Configuración del proyecto Django
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── eventos/                  # App de gestión de eventos
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    └── templates/
        └── eventos/
            ├── base.html
            ├── lista_eventos.html
            ├── detalle_evento.html
            ├── lista_usuarios.html
            ├── formulario.html
            ├── confirmar_eliminar.html
            ├── consulta_usuarios_por_evento.html
            ├── consulta_eventos_del_mes.html
            ├── consulta_usuarios_mas_activos.html
            └── consulta_eventos_por_organizador.html
```

---

## 🛠️ Modelos de datos

| Modelo | Campos principales | Relaciones |
|--------|-------------------|------------|
| **Usuario** | nombre, email | — |
| **Evento** | título, descripción, fecha | organizador (FK → Usuario) |
| **RegistroEvento** | usuario, evento, fecha_registro | usuario (FK), evento (FK) |

---

## ⚡ Requisitos

- Python 3.10+
- Django 6.1+

Instalar dependencias:
```bash
pip install -r requirements.txt
```

---

## 🚀 Instalación y ejecución

1. Clonar el repositorio:
```bash
git clone https://github.com/TU_USUARIO/LAB_08.git
cd LAB_08/gestion_eventos
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/Mac
```

3. Instalar Django:
```bash
pip install -r requirements.txt
```

4. Aplicar migraciones:
```bash
python manage.py migrate
```

5. Crear superusuario (para acceder al admin):
```bash
python manage.py createsuperuser
```

6. Levantar el servidor:
```bash
python manage.py runserver
```

7. Acceder en el navegador:
   - **Sistema:** `http://127.0.0.1:8000/`
   - **Admin:** `http://127.0.0.1:8000/admin/`

---

## 🔗 URLs principales

| Página | URL |
|--------|-----|
| Listado de eventos | `/` |
| Listado de usuarios | `/usuarios/` |
| Crear evento | `/eventos/crear/` |
| Crear usuario | `/usuarios/crear/` |
| Detalle de evento | `/eventos/<id>/` |
| Editar evento | `/eventos/<id>/editar/` |
| Eliminar evento | `/eventos/<id>/eliminar/` |
| Registrar usuario en evento | `/eventos/<id>/registrarse/` |
| Admin de Django | `/admin/` |

---

## 🔍 Consultas avanzadas implementadas

| Consulta | URL |
|----------|-----|
| Usuarios registrados en un evento específico | `/consultas/usuarios-por-evento/<id>/` |
| Eventos de este mes | `/consultas/eventos-del-mes/` |
| Usuarios más activos (annotate) | `/consultas/usuarios-mas-activos/` |
| Eventos organizados por un usuario | `/consultas/eventos-por-organizador/<id>/` |

---

## 🧪 Consultas ORM utilizadas

- `filter()`, `exclude()`, `get()`, `all()`
- `order_by()`, `reverse()`
- `count()`
- `update()`, `delete()`
- `annotate(Count(...))`
- `aggregate(Count(...))`
- `Q objects` para consultas complejas (OR/AND)

---

## 👨‍💻 Autor

Desarrollado como parte del Laboratorio 7 - ORM en Django, Tecsup.
