from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

# Create your views here.
def index(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()
    artistas = Producto.ARTISTA_CHOICES
    
    context = {
        'productos': productos,
        'categorias': categorias,
        'artistas': [artista[0] for artista in artistas],
    }
    return render(request, 'index.html', context)

def categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    categorias = Categoria.objects.all()
    artistas = Producto.ARTISTA_CHOICES
    
    context = {
        'categoria': categoria,
        'productos': productos,
        'categorias': categorias,
        'artistas': [artista[0] for artista in artistas],
    }
    return render(request, 'categoria.html', context)

def artista(request, artista_nombre):
    productos = Producto.objects.filter(artista=artista_nombre)
    categorias = Categoria.objects.all()
    artistas = Producto.ARTISTA_CHOICES
    
    # Obtener el nombre legible del artista
    artista_legible = dict(artistas).get(artista_nombre, artista_nombre)
    
    context = {
        'artista_nombre': artista_legible,
        'productos': productos,
        'categorias': categorias,
        'artistas': [artista[0] for artista in artistas],
    }
    return render(request, 'artista.html', context)

def detalle(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    categorias = Categoria.objects.all()
    artistas = Producto.ARTISTA_CHOICES
    
    context = {
        'producto': producto,
        'categorias': categorias,
        'artistas': [artista[0] for artista in artistas],
    }
    return render(request, 'detalle.html', context)

def ofertas(request):
    productos_oferta = Producto.objects.filter(en_oferta=True)
    categorias = Categoria.objects.all()
    artistas = Producto.ARTISTA_CHOICES
    
    context = {
        'productos': productos_oferta,
        'categorias': categorias,
        'artistas': [artista[0] for artista in artistas],
    }
    return render(request, 'ofertas.html', context)