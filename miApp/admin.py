from django.contrib import admin
from .models import Producto, Categoria

# Register your models here.
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'artista', 'precio', 'precio_original', 'en_oferta', 'stock', 'categoria']
    list_filter = ['artista', 'categoria', 'en_oferta']
    search_fields = ['nombre', 'artista']
    fieldsets = [
        ('Información Básica', {
            'fields': ['nombre', 'artista', 'descripcion', 'imagen']
        }),
        ('Precios y Stock', {
            'fields': ['precio', 'precio_original', 'en_oferta', 'stock']
        }),
        ('Categorización', {
            'fields': ['categoria', 'fecha_lanzamiento']
        }),
    ]

admin.site.register(Producto, ProductoAdmin)
admin.site.register(Categoria)