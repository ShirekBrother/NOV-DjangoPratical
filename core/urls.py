from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from blog.views import blog_list, blog_create, blog_update, blog_delete

def home(request):
    return render(request, 'index.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('blogs/', blog_list, name='blogs'),
    path('blogs/create/', blog_create, name='blog_create'),
    path('blogs/<int:pk>/edit/', blog_update, name='blog_update'),
    path('blogs/<int:pk>/delete/', blog_delete, name='blog_delete'),
]
