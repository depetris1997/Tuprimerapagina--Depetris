from django import forms
from .models import Author, Category, Post

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'email', 'bio']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'author', 'category']

class SearchForm(forms.Form):
    q = forms.CharField(label='Buscar', max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Buscar posts...'}))
