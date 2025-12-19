from django.urls import path
from .views import BlogListView, BlogDetaiLView

urlpatterns = [
    path('', BlogListView.as_view(), name='blog_list_view'),
    path('blog/<int:pk>/', BlogDetaiLView.as_view(), name='blog_detail')
]