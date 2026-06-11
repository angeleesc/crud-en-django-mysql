from django.urls import path
from . import views

app_name = "catalogo"

urlpatterns = [
    # ── Autores ────────────────────────────────────────
    path("autores/", views.AutorListCreateView.as_view(), name="autor-list-create"),
    path("autores/<int:pk>/", views.AutorRetrieveUpdateDestroyView.as_view(), name="autor-detail"),

    # ── Categorías ─────────────────────────────────────
    path("categorias/", views.CategoriaListCreateView.as_view(), name="categoria-list-create"),
    path("categorias/<int:pk>/", views.CategoriaRetrieveUpdateDestroyView.as_view(), name="categoria-detail"),

    # ── Libros ─────────────────────────────────────────
    path("libros/", views.LibroListCreateView.as_view(), name="libro-list-create"),
    path("libros/<int:pk>/", views.LibroRetrieveUpdateDestroyView.as_view(), name="libro-detail"),
]
