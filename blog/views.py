from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Blog


def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'blogs.html', {'blogs': blogs})

def blog_create(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        category = request.POST.get('category', '').strip() or 'General'
        author = request.POST.get('author', '').strip() or 'Admin'
        content = request.POST.get('content', '').strip()

        if not title and not content:
            messages.error(request, 'Please enter the blog title and content.')
            return render(request, 'blog_form.html', {
                'action': 'Create',
                'blog': {'title': title, 'category': category, 'author': author, 'content': content}
            })

        if not title:
            messages.error(request, 'Please enter the blog title.')
            return render(request, 'blog_form.html', {
                'action': 'Create',
                'blog': {'title': title, 'category': category, 'author': author, 'content': content}
            })

        if not content:
            messages.error(request, 'Please enter the blog content.')
            return render(request, 'blog_form.html', {
                'action': 'Create',
                'blog': {'title': title, 'category': category, 'author': author, 'content': content}
            })

        Blog.objects.create(title=title, category=category, author=author, content=content)
        messages.success(request, 'Blog created successfully!')
        return redirect('blogs')

    return render(request, 'blog_form.html', {'action': 'Create'})

def blog_update(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        category = request.POST.get('category', '').strip() or 'General'
        author = request.POST.get('author', '').strip() or 'Admin'
        content = request.POST.get('content', '').strip()

        if not title and not content:
            messages.error(request, 'Please enter the blog title and content.')
            return render(request, 'blog_form.html', {'blog': blog, 'action': 'Update'})

        if not title:
            messages.error(request, 'Please enter the blog title.')
            return render(request, 'blog_form.html', {'blog': blog, 'action': 'Update'})

        if not content:
            messages.error(request, 'Please enter the blog content.')
            return render(request, 'blog_form.html', {'blog': blog, 'action': 'Update'})

        blog.title = title
        blog.category = category
        blog.author = author
        blog.content = content
        blog.save()
        messages.success(request, 'Blog updated successfully!')
        return redirect('blogs')

    return render(request, 'blog_form.html', {'blog': blog, 'action': 'Update'})

def blog_delete(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        blog.delete()
        messages.success(request, 'Blog deleted successfully!')
    return redirect('blogs')
