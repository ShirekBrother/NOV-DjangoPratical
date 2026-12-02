from django.shortcuts import render, redirect, get_object_or_404
from .models import Blog

# READ: Show all blogs
def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'blogs.html', {'blogs': blogs})

# CREATE: Redirect to form page & save new blog
def blog_create(request):
    if request.method == 'POST':
        Blog.objects.create(
            title=request.POST.get('title'),
            category=request.POST.get('category') or 'General',
            author=request.POST.get('author') or 'Admin',
            content=request.POST.get('content'),
        )
        return redirect('blogs')
    return render(request, 'blog_form.html', {'action': 'Create'})

# UPDATE: Edit an existing blog
def blog_update(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        blog.title = request.POST.get('title')
        blog.category = request.POST.get('category') or 'General'
        blog.author = request.POST.get('author') or 'Admin'
        blog.content = request.POST.get('content')
        blog.save()
        return redirect('blogs')
    return render(request, 'blog_form.html', {'blog': blog, 'action': 'Update'})

# DELETE: Remove a blog
def blog_delete(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        blog.delete()
    return redirect('blogs')
