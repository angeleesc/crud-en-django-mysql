from django.db import models


class Autor(models.Model):
    """Modelo que representa a un autor de libros."""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    nacionalidad = models.CharField(max_length=80, verbose_name="Nacionalidad", blank=True, default="")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de nacimiento", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Categoria(models.Model):
    """Modelo que representa una categoría o género literario."""
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    """Modelo principal que representa un libro en la librería."""
    titulo = models.CharField(max_length=200, verbose_name="Título")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN")
    autor = models.ForeignKey(
        Autor,
        on_delete=models.PROTECT,
        related_name="libros",
        verbose_name="Autor"
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="libros",
        verbose_name="Categoría"
    )
    precio = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Precio (S/.)")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    fecha_publicacion = models.DateField(verbose_name="Fecha de publicación", null=True, blank=True)
    disponible = models.BooleanField(default=True, verbose_name="Disponible")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
        ordering = ["titulo"]

    def __str__(self):
        return f"{self.titulo} - {self.autor}"
