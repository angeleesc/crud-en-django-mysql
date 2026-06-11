from rest_framework import generics, filters
from .models import Autor, Categoria, Libro
from .serializers import AutorSerializer, CategoriaSerializer, LibroSerializer, LibroDetalleSerializer


# ─── Vistas de Autor ────────────────────────────────────────────────────────

class AutorListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/autores/   → Lista todos los autores
    POST /api/autores/   → Crea un nuevo autor
    """
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre", "apellido", "nacionalidad"]
    ordering_fields = ["apellido", "nombre", "created_at"]


class AutorRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/autores/<id>/  → Obtiene un autor
    PUT    /api/autores/<id>/  → Actualiza completamente
    PATCH  /api/autores/<id>/  → Actualiza parcialmente
    DELETE /api/autores/<id>/  → Elimina
    """
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


# ─── Vistas de Categoría ─────────────────────────────────────────────────────

class CategoriaListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/categorias/  → Lista todas las categorías
    POST /api/categorias/  → Crea una nueva categoría
    """
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["nombre"]


class CategoriaRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/categorias/<id>/  → Obtiene una categoría
    PUT    /api/categorias/<id>/  → Actualiza completamente
    PATCH  /api/categorias/<id>/  → Actualiza parcialmente
    DELETE /api/categorias/<id>/  → Elimina
    """
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


# ─── Vistas de Libro ─────────────────────────────────────────────────────────

class LibroListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/libros/  → Lista todos los libros
    POST /api/libros/  → Crea un nuevo libro
    """
    queryset = Libro.objects.select_related("autor", "categoria").all()
    serializer_class = LibroSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["titulo", "isbn", "autor__nombre", "autor__apellido"]
    ordering_fields = ["titulo", "precio", "stock", "created_at"]

    def get_queryset(self):
        qs = super().get_queryset()
        # Filtro opcional por disponibilidad: /api/libros/?disponible=true
        disponible = self.request.query_params.get("disponible")
        if disponible is not None:
            qs = qs.filter(disponible=disponible.lower() == "true")
        # Filtro por categoría: /api/libros/?categoria=1
        categoria_id = self.request.query_params.get("categoria")
        if categoria_id:
            qs = qs.filter(categoria_id=categoria_id)
        return qs


class LibroRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/libros/<id>/  → Obtiene un libro (detalle con autor y categoría anidados)
    PUT    /api/libros/<id>/  → Actualiza completamente
    PATCH  /api/libros/<id>/  → Actualiza parcialmente
    DELETE /api/libros/<id>/  → Elimina
    """
    queryset = Libro.objects.select_related("autor", "categoria").all()

    def get_serializer_class(self):
        # Para GET devuelve datos anidados; para PUT/PATCH usa IDs
        if self.request.method == "GET":
            return LibroDetalleSerializer
        return LibroSerializer
