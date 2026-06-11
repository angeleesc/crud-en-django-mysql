# Informe: CRUD de Librería con Django y MySQL

**Asignatura:** Programación Web / Desarrollo Backend  
**Alumno:** [Tu nombre aquí]  
**Fecha:** Junio 2026  
**Tecnologías:** Python 3.12 · Django 6.0 · Django REST Framework 3.17 · MySQL 8.x · Docker · Docker Compose

---

## Índice

1. [Introducción](#1-introducción)  
2. [Configuración del entorno y base de datos](#2-configuración-del-entorno-y-base-de-datos)  
3. [Creación de modelos básicos](#3-creación-de-modelos-básicos)  
4. [Registro de modelos en el panel de administración](#4-registro-de-modelos-en-el-panel-de-administración)  
5. [Implementación de API REST básica](#5-implementación-de-api-rest-básica)  
6. [Pruebas de la API](#6-pruebas-de-la-api)  
7. [Conclusiones](#7-conclusiones)  

> **Nota sobre Docker:** La sección **2.2** cubre el levantamiento de la base de datos MySQL usando Docker Compose, método utilizado en este proyecto en lugar de una instalación local de MySQL.

---

## 1. Introducción

El objetivo de esta actividad es desarrollar un sistema CRUD (Create, Read, Update, Delete) para una **librería**, utilizando el framework **Django** junto con **MySQL** como sistema gestor de base de datos relacional. Para exponer los datos como servicios web se utiliza **Django REST Framework (DRF)**.

El proyecto gestiona tres entidades principales:
- **Autor**: personas que escriben libros.
- **Categoría**: clasificación temática de los libros.
- **Libro**: recurso principal con relaciones hacia Autor y Categoría.

---

## 2. Configuración del entorno y base de datos

### 2.1 Requisitos previos

Antes de comenzar, se debe tener instalado:

| Herramienta | Versión utilizada | Descarga |
|-------------|-------------------|----------|
| Python      | 3.12.10           | https://python.org |
| Docker Desktop | 4.x (incluye Docker Compose) | https://www.docker.com/products/docker-desktop/ |
| pip         | (incluido con Python) | — |

### 2.2 Levantamiento de la base de datos con Docker Compose

En lugar de instalar MySQL localmente, se optó por utilizar **Docker Compose** para levantar un contenedor con MySQL 8.0. Esto simplifica la configuración del entorno y garantiza que todos los desarrolladores usen exactamente la misma versión y configuración de la base de datos.

#### ¿Qué es Docker Compose?

Docker Compose es una herramienta que permite definir y ejecutar múltiples contenedores Docker mediante un archivo de configuración en formato YAML (`docker-compose.yml`). Con un solo comando se levanta toda la infraestructura necesaria.

#### Archivo `docker-compose.yml`

Se creó el siguiente archivo en la raíz del proyecto:

```yaml
version: '3.8'

services:
  db:
    image: mysql:8.0
    container_name: libreria_mysql_db
    restart: always
    environment:
      MYSQL_DATABASE: libreria_db
      MYSQL_ROOT_PASSWORD: tu_password
    ports:
      - "3306:3306"
    volumes:
      - mysql_data:/var/lib/mysql

volumes:
  mysql_data:
```

**Explicación de cada campo:**

| Campo | Descripción |
|-------|-------------|
| `image: mysql:8.0` | Imagen oficial de MySQL versión 8.0 desde Docker Hub |
| `container_name` | Nombre del contenedor para identificarlo fácilmente |
| `restart: always` | El contenedor se reinicia automáticamente si se detiene |
| `MYSQL_DATABASE` | Nombre de la base de datos creada al iniciar |
| `MYSQL_ROOT_PASSWORD` | Contraseña del usuario `root` |
| `ports: 3306:3306` | Mapea el puerto del contenedor al puerto local |
| `volumes: mysql_data` | Volumen persistente para que los datos no se pierdan al apagar el contenedor |

#### Iniciar el contenedor

```powershell
docker compose up -d
```

El flag `-d` (detached) ejecuta los contenedores en segundo plano. Al ejecutar este comando, Docker descarga la imagen de MySQL automáticamente si no la tiene, crea la base de datos `libreria_db` y la deja lista para recibir conexiones.

**Salida esperada:**
```
[+] Running 2/2
  Container libreria_mysql_db  Started
```

#### Comandos útiles de Docker

```powershell
# Ver contenedores en ejecución
docker ps

# Detener el contenedor
docker compose down

# Ver logs de la base de datos
docker compose logs db

# Conectarse al MySQL dentro del contenedor
docker exec -it libreria_mysql_db mysql -u root -p
```

> **Ventaja clave:** Al usar Docker, no es necesario instalar MySQL en la máquina local. El entorno es reproducible en cualquier sistema operativo que tenga Docker instalado.

### 2.3 Creación y activación del entorno virtual

```powershell
# Crear el entorno virtual
python -m venv venv

# Activar en Windows (PowerShell)
.\venv\Scripts\Activate.ps1
```

El entorno virtual aísla las dependencias del proyecto del resto del sistema, evitando conflictos entre versiones.

### 2.4 Instalación de dependencias

```powershell
pip install django djangorestframework mysqlclient
```

| Paquete            | Versión  | Propósito |
|--------------------|----------|-----------|
| `django`           | 6.0.6    | Framework web principal |
| `djangorestframework` | 3.17.1 | Herramientas para APIs REST |
| `mysqlclient`      | 2.2.8    | Conector Python–MySQL nativo |

Para guardar las dependencias exactas:

```powershell
pip freeze > requirements.txt
```

**Resultado del `requirements.txt`:**
```
asgiref==3.11.1
Django==6.0.6
djangorestframework==3.17.1
mysqlclient==2.2.8
sqlparse==0.5.5
tzdata==2026.2
```

### 2.5 Creación del proyecto y la aplicación Django

```powershell
# Crear el proyecto principal
django-admin startproject libreria .

# Crear la aplicación de catálogo
python manage.py startapp catalogo
```

> El punto (`.`) al final de `startproject` indica que los archivos se crean en el directorio actual, evitando una carpeta extra anidada.

**Estructura resultante:**
```
tareas-uni/
├── libreria/          <- Configuración global del proyecto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── catalogo/          <- Lógica de la librería
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── admin.py
├── manage.py
├── requirements.txt
├── docker-compose.yml     <- Contenedor MySQL con Docker
├── .gitignore
└── crear_base_datos.sql   <- Script SQL de referencia
```

### 2.6 Configuración de la conexión MySQL en `settings.py`

Se editó el archivo `libreria/settings.py` para:

1. **Agregar las aplicaciones** al array `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Apps de terceros
    'rest_framework',
    # Apps propias
    'catalogo',
]
```

2. **Configurar la base de datos MySQL** (reemplazando SQLite):

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'libreria_db',       # Nombre de la BD creada en MySQL
        'USER': 'root',              # Usuario de MySQL
        'PASSWORD': 'tu_password',   # Contraseña de MySQL
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',    # Consistente con la BD
        },
    }
}
```

3. **Configurar idioma y zona horaria** para Perú:

```python
LANGUAGE_CODE = 'es-pe'
TIME_ZONE = 'America/Lima'
USE_I18N = True
USE_TZ = True
```

### 2.7 Ejecución de migraciones iniciales

```powershell
python manage.py migrate
```

Este comando crea las tablas del sistema de Django (usuarios, sesiones, permisos, etc.) en la base de datos MySQL.

**Salida esperada:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  Applying sessions.0001_initial... OK
  ...
```

---

## 3. Creación de modelos básicos

Los modelos se definen en `catalogo/models.py`. Cada clase representa una tabla en la base de datos.

### 3.1 Código de los modelos

```python
from django.db import models


class Autor(models.Model):
    """Representa a un autor de libros."""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    nacionalidad = models.CharField(max_length=80, blank=True, default="")
    fecha_nacimiento = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Categoria(models.Model):
    """Categoría o género literario."""
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    """Libro de la librería (entidad principal)."""
    titulo = models.CharField(max_length=200, verbose_name="Título")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN")
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name="libros")
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL,
                                   null=True, blank=True, related_name="libros")
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    descripcion = models.TextField(blank=True)
    fecha_publicacion = models.DateField(null=True, blank=True)
    disponible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
        ordering = ["titulo"]

    def __str__(self):
        return f"{self.titulo} - {self.autor}"
```

### 3.2 Tipos de campo utilizados

| Campo | Tipo Django | Descripción |
|-------|------------|-------------|
| `nombre`, `titulo` | `CharField` | Texto de longitud limitada |
| `descripcion` | `TextField` | Texto largo sin límite |
| `precio` | `DecimalField` | Número decimal con precisión exacta |
| `stock` | `PositiveIntegerField` | Entero positivo (>= 0) |
| `disponible` | `BooleanField` | Verdadero/Falso |
| `fecha_publicacion` | `DateField` | Solo fecha (sin hora) |
| `created_at` | `DateTimeField(auto_now_add=True)` | Se asigna automáticamente al crear |
| `updated_at` | `DateTimeField(auto_now=True)` | Se actualiza en cada guardado |
| `autor` | `ForeignKey` | Relación muchos-a-uno con Autor |
| `categoria` | `ForeignKey` | Relación muchos-a-uno con Categoría |

### 3.3 Aplicar las migraciones

```powershell
# Generar el archivo de migración
python manage.py makemigrations catalogo

# Aplicar a la base de datos
python manage.py migrate
```

**Salida de `makemigrations`:**
```
Migrations for 'catalogo':
  catalogo/migrations/0001_initial.py
    - Create model Autor
    - Create model Categoria
    - Create model Libro
```

Esto crea las tablas `catalogo_autor`, `catalogo_categoria` y `catalogo_libro` en MySQL.

---

## 4. Registro de modelos en el panel de administración

### 4.1 Código de `catalogo/admin.py`

```python
from django.contrib import admin
from .models import Autor, Categoria, Libro


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "nacionalidad", "fecha_nacimiento")
    search_fields = ("nombre", "apellido", "nacionalidad")
    list_filter = ("nacionalidad",)


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion")
    search_fields = ("nombre",)


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "categoria", "precio", "stock", "disponible")
    list_filter = ("disponible", "categoria", "autor")
    search_fields = ("titulo", "isbn", "autor__nombre", "autor__apellido")
    list_editable = ("precio", "stock", "disponible")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Información Principal", {
            "fields": ("titulo", "isbn", "autor", "categoria")
        }),
        ("Detalles", {
            "fields": ("descripcion", "fecha_publicacion", "precio", "stock", "disponible")
        }),
        ("Registro", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
```

**Explicación de las opciones:**
- `list_display`: columnas visibles en la lista.
- `search_fields`: campos en los que opera el buscador.
- `list_filter`: filtros laterales por campo.
- `list_editable`: campos editables directamente desde la lista.
- `fieldsets`: agrupa los campos en secciones dentro del formulario de detalle.

### 4.2 Creación del superusuario

```powershell
python manage.py createsuperuser
```

Se solicitará:
```
Username: admin
Email address: admin@libreria.com
Password: ********
Password (again): ********
Superuser created successfully.
```

### 4.3 Acceso al panel

1. Iniciar el servidor: `python manage.py runserver`
2. Abrir en el navegador: `http://127.0.0.1:8000/admin/`
3. Ingresar con las credenciales creadas.

En el panel se pueden crear registros de prueba para **Autores**, **Categorías** y **Libros** directamente desde la interfaz gráfica.

---

## 5. Implementación de API REST básica

### 5.1 Serializers (`catalogo/serializers.py`)

Los serializers convierten los objetos Python (instancias de modelos) a formato JSON y viceversa.

```python
from rest_framework import serializers
from .models import Autor, Categoria, Libro


class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = ["id", "nombre", "apellido", "nacionalidad",
                  "fecha_nacimiento", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ["id", "nombre", "descripcion", "created_at"]
        read_only_fields = ["created_at"]


class LibroSerializer(serializers.ModelSerializer):
    autor_nombre = serializers.SerializerMethodField(read_only=True)
    categoria_nombre = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Libro
        fields = ["id", "titulo", "isbn", "autor", "autor_nombre",
                  "categoria", "categoria_nombre", "precio", "stock",
                  "descripcion", "fecha_publicacion", "disponible",
                  "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]

    def get_autor_nombre(self, obj):
        return str(obj.autor) if obj.autor else None

    def get_categoria_nombre(self, obj):
        return str(obj.categoria) if obj.categoria else None
```

### 5.2 Vistas genéricas (`catalogo/views.py`)

Se usan las vistas genéricas de DRF que implementan CRUD automáticamente:

| Clase | Métodos HTTP | Función |
|-------|-------------|---------|
| `ListCreateAPIView` | GET, POST | Listar todos y crear nuevo |
| `RetrieveUpdateDestroyAPIView` | GET, PUT, PATCH, DELETE | Obtener, actualizar y eliminar por ID |

### 5.3 URLs configuradas

**Endpoints disponibles:**

| Método | URL | Descripción |
|--------|-----|-------------|
| GET    | `/api/autores/` | Listar todos los autores |
| POST   | `/api/autores/` | Crear un autor |
| GET    | `/api/autores/1/` | Ver autor con ID 1 |
| PUT    | `/api/autores/1/` | Actualizar autor completamente |
| PATCH  | `/api/autores/1/` | Actualizar autor parcialmente |
| DELETE | `/api/autores/1/` | Eliminar autor |
| GET    | `/api/categorias/` | Listar categorías |
| POST   | `/api/categorias/` | Crear categoría |
| GET    | `/api/libros/` | Listar libros |
| POST   | `/api/libros/` | Crear libro |
| GET    | `/api/libros/1/` | Ver libro con detalle anidado |
| PUT    | `/api/libros/1/` | Actualizar libro |
| DELETE | `/api/libros/1/` | Eliminar libro |

---

## 6. Pruebas de la API

### 6.1 Iniciar el servidor

```powershell
python manage.py runserver
```

Salida:
```
Django version 6.0.6, using settings 'libreria.settings'
Starting development server at http://127.0.0.1:8000/
```

### 6.2 Crear un autor (POST)

**Petición:**
```http
POST http://127.0.0.1:8000/api/autores/
Content-Type: application/json

{
    "nombre": "Gabriel",
    "apellido": "García Márquez",
    "nacionalidad": "Colombiana",
    "fecha_nacimiento": "1927-03-06"
}
```

**Respuesta (201 Created):**
```json
{
    "id": 1,
    "nombre": "Gabriel",
    "apellido": "García Márquez",
    "nacionalidad": "Colombiana",
    "fecha_nacimiento": "1927-03-06",
    "created_at": "2026-06-11T18:30:00.000000Z",
    "updated_at": "2026-06-11T18:30:00.000000Z"
}
```

### 6.3 Crear un libro (POST)

**Petición:**
```http
POST http://127.0.0.1:8000/api/libros/
Content-Type: application/json

{
    "titulo": "Cien años de soledad",
    "isbn": "9780307474728",
    "autor": 1,
    "categoria": 1,
    "precio": "45.90",
    "stock": 15,
    "disponible": true
}
```

**Respuesta (201 Created):**
```json
{
    "id": 1,
    "titulo": "Cien años de soledad",
    "isbn": "9780307474728",
    "autor": 1,
    "autor_nombre": "Gabriel García Márquez",
    "categoria": 1,
    "categoria_nombre": "Realismo Mágico",
    "precio": "45.90",
    "stock": 15,
    "disponible": true,
    "created_at": "2026-06-11T18:31:00.000000Z",
    "updated_at": "2026-06-11T18:31:00.000000Z"
}
```

### 6.4 Listar libros con filtros (GET)

```
GET /api/libros/?disponible=true&search=soledad
```

### 6.5 Actualización parcial (PATCH)

```http
PATCH http://127.0.0.1:8000/api/libros/1/
Content-Type: application/json

{
    "precio": "39.90",
    "stock": 20
}
```

### 6.6 Eliminar un registro (DELETE)

```http
DELETE http://127.0.0.1:8000/api/libros/1/
```

Respuesta: `204 No Content`

---

## 7. Conclusiones

A lo largo de esta actividad se logró:

1. **Configurar correctamente el entorno** de desarrollo con Python 3.12, Django 6.0 y MySQL 8, utilizando un entorno virtual para aislar las dependencias del proyecto del sistema operativo.

2. **Levantar la base de datos con Docker Compose**, eliminando la necesidad de instalar MySQL localmente. El uso de un volumen persistente (`mysql_data`) garantiza que los datos sobreviven al reinicio del contenedor, y la configuración en un solo archivo YAML hace el entorno completamente reproducible.

3. **Diseñar e implementar modelos relacionales** con tres entidades principales (Autor, Categoría, Libro) utilizando los tipos de campo apropiados de Django ORM, incluyendo relaciones de llave foránea con políticas de eliminación configuradas (`PROTECT` para autores, `SET_NULL` para categorías).

4. **Integrar el panel de administración de Django**, logrando una interfaz gráfica para gestionar los datos sin necesidad de SQL manual, gracias al registro de modelos con configuraciones personalizadas.

5. **Desarrollar una API REST completa** con Django REST Framework, implementando las operaciones CRUD mediante vistas genéricas con soporte para búsqueda, ordenamiento y filtros por parámetros de consulta.

6. **Separar responsabilidades** siguiendo el patrón MVT (Model-View-Template) de Django, donde los serializers actúan como capa de transformación entre modelos Python y JSON.

El uso de vistas genéricas de DRF permitió implementar CRUD completo con mínimas líneas de código. La combinación de Docker Compose para la infraestructura y Django para la lógica de negocio refleja una arquitectura moderna, práctica y reproducible para entornos de desarrollo.

---

*Para ejecutar el proyecto: iniciar el contenedor con `docker compose up -d`, activar el entorno virtual, ejecutar `python manage.py migrate` y luego `python manage.py runserver`.*
