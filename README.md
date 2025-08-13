# TuPrimeraPagina+Depetris

Mini-blog en Django siguiendo la consigna: patrón MVT, herencia de plantillas, 3 modelos, formularios de alta y búsqueda.

## Estructura
- App principal: `blog`
- Modelos: `Author`, `Category`, `Post` (relaciones: Post -> Author (FK), Post -> Category (FK opcional))
- Formularios de alta: uno por cada modelo (ModelForm)
- Búsqueda: en `Post` por título, contenido y nombre de autor
- Herencia de plantillas: `base.html` + vistas que extienden

## Requisitos previos
- Python 3.10+ recomendado
- pip
- (opcional) virtualenv

## Instalación y ejecución (local)
```bash
# 1) Clonar el repo o colocar estos archivos en una carpeta llamada TuPrimeraPagina+Depetris
cd TuPrimeraPagina+Depetris

# 2) Crear y activar un entorno virtual (opcional pero recomendado)
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3) Instalar dependencias
pip install -r requirements.txt

# 4) Aplicar migraciones
python manage.py migrate

# 5) Crear superusuario (opcional para admin)
python manage.py createsuperuser

# 6) Ejecutar servidor
python manage.py runserver
```

## Cómo probar (orden sugerido)
1. Ir a `http://127.0.0.1:8000/` → verás la **home** con los últimos posts (vacío al principio).
2. Crear un **Autor**: Navbar → *Nuevo Autor*. Completar y guardar.
3. Crear una **Categoría**: Navbar → *Nueva Categoría*.
4. Crear un **Post**: Navbar → *Nuevo Post* (elige el autor y la categoría).
5. Probar la **Búsqueda**: desde el buscador del navbar o en `Buscar` ingresando un término (título/fragmento/autor).
6. (Opcional) Entrar al **admin** en `/admin/` con el superusuario para ver/editar datos.

## Validación de la consigna
- **Patrón MVT**: `models.py`, `views.py`, `templates/*`.
- **Herencia de HTML**: todas las vistas extienden `blog/base.html`.
- **3 clases**: `Author`, `Category`, `Post`.
- **Formularios de alta**: `AuthorForm`, `CategoryForm`, `PostForm` con vistas `create_*`.
- **Formulario de búsqueda**: `SearchForm` + vista `search` (+ campo en navbar).
- **Readme**: este archivo 😉

## Subir a GitHub (paso a paso)
> Repositorio con nombre **TuPrimeraPagina+Depetris**

```bash
# 1) Inicializar repo
git init
git add .
git commit -m "Entrega: TuPrimeraPagina+Depetris - mini blog Django"

# 2) Crear repo vacío en GitHub llamado "TuPrimeraPagina+Depetris"
# (usar la web de GitHub). Copiar la URL del repositorio remoto, por ejemplo:
# https://github.com/tu-usuario/TuPrimeraPagina-Depetris.git
# o git@github.com:tu-usuario/TuPrimeraPagina-Depetris.git

# 3) Asociar y pushear
git branch -M main
git remote add origin <URL-DEL-REPO>
git push -u origin main
```

## Notas
- `SECRET_KEY` en `settings.py` es de desarrollo. Para producción generá uno propio.
- Base de datos: SQLite (archivo `db.sqlite3`), sin configuración adicional.
