from django.views.generic import ListView, DetailView

from .models import BlogModel

class BlogListView(ListView):
    model = BlogModel
    template_name = 'home.html'
    context_object_name = 'blogs'

class BlogDetaiLView(DetailView):
    model = BlogModel
    template_name = 'blog_detail.html'

