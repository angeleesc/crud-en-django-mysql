from django.contrib import admin
from .models import Autor, Categoria, Libro


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "nacionalidad", "fecha_nacimiento")
    search_fields = ("nombre", "apellido", "nacionalidad")
    list_filter = ("nacionalidad",)
    ordering = ("apellido", "nombre")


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
    date_hierarchy = "created_at"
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
