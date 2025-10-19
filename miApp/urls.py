from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('categoria/<int:categoria_id>/', views.categoria, name='categoria'),
    path('artista/<str:artista_nombre>/', views.artista, name='artista'),
    path('producto/<int:producto_id>/', views.detalle, name='detalle'),
]