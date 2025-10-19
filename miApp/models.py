from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Producto(models.Model):

    ARTISTA_CHOICES = [
        ('bts', 'BTS'),
        ('blackpink', 'BLACKPINK'),
        ('twice', 'TWICE'),
        ('stray_kids', 'Stray Kids'),
        ('new_jeans', 'NewJeans'),
        ('ive', 'IVE'),
        ('enhypen', 'ENHYPEN'),
        ('aespa', 'aespa'),
        ('katseye', 'Katseye'),
        ('cortis', 'CORTIS'),
        ('q-are', 'Q-ARE'),
        ('iu', 'IU'),
    ]

    nombre = models.CharField(max_length=200)
    artista = models.CharField(max_length=20, choices=ARTISTA_CHOICES)
    precio = models.IntegerField()
    precio_original = models.IntegerField(null=True, blank=True)
    en_oferta = models.BooleanField(default=False)
    stock = models.IntegerField()
    descripcion = models.TextField()
    imagen = models.CharField(max_length=500, blank=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, null=True)
    fecha_lanzamiento = models.DateField(null=True, blank=True)
    
    def precio_formateado(self):
        return f"{self.precio:,}"
    def precio_original_formateado(self):
        if self.precio_original:
            return f"{self.precio_original:,}"
        return ""
    
    def calcular_descuento(self):
        if self.precio_original and self.precio_original > self.precio:
            return int(((self.precio_original - self.precio) / self.precio_original) * 100)
        return 0
    
    def __str__(self):
        return f"{self.nombre} - {self.get_artista_display()}"