from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('autores/nuevo/', views.create_author, name='create_author'),
    path('categorias/nueva/', views.create_category, name='create_category'),
    path('posts/nuevo/', views.create_post, name='create_post'),
    path('buscar/', views.search, name='search'),
]
