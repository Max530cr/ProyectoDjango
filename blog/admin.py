from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    # Esto le dice a Django qué columnas mostrar en la lista del admin
    list_display = ('title', 'author', 'published')

    # Esto agrega un panel lateral derecho para filtrar rápidamente
    list_filter = ('published',)