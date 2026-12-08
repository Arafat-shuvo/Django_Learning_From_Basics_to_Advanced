from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import PostForm
from .models import Post


class PostListView(ListView):
    model = Post
    paginate_by = 5

    def get_queryset(self):
        queryset = Post.objects.filter(published=True).select_related('author', 'category')
        query = self.request.GET.get('q', '').strip()
        if query:
            queryset = queryset.filter(Q(title__icontains=query) | Q(content__icontains=query))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        return context


class PostDetailView(DetailView):
    model = Post

    def get_queryset(self):
        queryset = Post.objects.select_related('author', 'category')
        user = self.request.user
        if user.is_authenticated:
            return queryset.filter(Q(published=True) | Q(author=user))
        return queryset.filter(published=True)


class AuthorRequiredMixin(UserPassesTestMixin):
    """Only the author of the post may edit or delete it."""

    def test_func(self):
        return self.get_object().author == self.request.user


class PostCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Post
    form_class = PostForm
    success_message = 'Post created successfully.'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, AuthorRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Post
    form_class = PostForm
    success_message = 'Post updated successfully.'


class PostDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Post
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        messages.success(self.request, 'Post deleted.')
        return super().form_valid(form)
