from rest_framework import serializers
from .models import Autor, Categoria, Libro


class AutorSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Autor."""

    class Meta:
        model = Autor
        fields = ["id", "nombre", "apellido", "nacionalidad", "fecha_nacimiento", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]


class CategoriaSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Categoría."""

    class Meta:
        model = Categoria
        fields = ["id", "nombre", "descripcion", "created_at"]
        read_only_fields = ["created_at"]


class LibroSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Libro (con IDs de relaciones)."""
    # Campos de solo lectura para mostrar nombres en GET
    autor_nombre = serializers.SerializerMethodField(read_only=True)
    categoria_nombre = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Libro
        fields = [
            "id", "titulo", "isbn",
            "autor", "autor_nombre",
            "categoria", "categoria_nombre",
            "precio", "stock", "descripcion",
            "fecha_publicacion", "disponible",
            "created_at", "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]

    def get_autor_nombre(self, obj):
        return str(obj.autor) if obj.autor else None

    def get_categoria_nombre(self, obj):
        return str(obj.categoria) if obj.categoria else None


class LibroDetalleSerializer(serializers.ModelSerializer):
    """Serializer con información completa anidada del libro."""
    autor = AutorSerializer(read_only=True)
    categoria = CategoriaSerializer(read_only=True)

    class Meta:
        model = Libro
        fields = "__all__"
