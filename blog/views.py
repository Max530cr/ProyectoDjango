from django.views.generic import ListView, CreateView, DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import Article
from .forms import ArticleForm
from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages


class ArticleListView(LoginRequiredMixin, ListView):
    """Cualquier usuario autenticado puede ver la lista."""
    model = Article
    template_name = 'blog/article_list.html'
    context_object_name = 'articles'

    def get_queryset(self):
        return Article.objects.filter(published=True)


class ArticleCreateView(PermissionRequiredMixin, CreateView):
    """Solo usuarios con permiso 'add_article' pueden crear."""
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'
    permission_required = 'blog.add_article'
    success_url = reverse_lazy('article_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class ArticleDeleteView(PermissionRequiredMixin, DeleteView):
    """Solo usuarios con permiso 'delete_article' pueden eliminar."""
    model = Article
    template_name = 'blog/article_confirm_delete.html'
    permission_required = 'blog.delete_article'
    success_url = reverse_lazy('article_list')


class ArticlePublishView(PermissionRequiredMixin, View):
    """Solo usuarios con permiso de publicar pueden hacerlo."""
    permission_required = 'blog.publish_article'

    def get(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        article.published = True
        article.save()
        messages.success(request, f'"{article.title}" ha sido publicado.')
        return redirect('article_list')

class ArticleUpdateView(PermissionRequiredMixin, UpdateView):
    """Solo usuarios con permiso 'change_article' pueden editar."""
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'
    permission_required = 'blog.change_article'
    raise_exception = True
    success_url = reverse_lazy('article_list')