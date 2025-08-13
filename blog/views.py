from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from .models import Author, Category, Post
from .forms import AuthorForm, CategoryForm, PostForm, SearchForm

def home(request):
    posts = Post.objects.all()
    form = SearchForm(request.GET or None)
    context = {
        'posts': posts[:5],  # últimos 5 posts
        'form': form
    }
    return render(request, 'blog/home.html', context)

def create_author(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Autor creado correctamente.')
            return redirect('home')
    else:
        form = AuthorForm()
    return render(request, 'blog/author_create.html', {'form': form})

def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría creada correctamente.')
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'blog/category_create.html', {'form': form})

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post creado correctamente.')
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'blog/post_create.html', {'form': form})

def search(request):
    form = SearchForm(request.GET or None)
    query = request.GET.get('q', '').strip()
    results = []
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query) | Q(author__name__icontains=query)
        ).select_related('author', 'category')
        if not results:
            messages.info(request, 'No se encontraron resultados para "{}".'.format(query))
    context = {'form': form, 'results': results, 'query': query}
    return render(request, 'blog/search_results.html', context)
