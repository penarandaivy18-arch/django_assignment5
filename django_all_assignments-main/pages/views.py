from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from pages.forms import PostForm, CommentForm
from pages.models import Post, Comment
from .models import Book, Category

def post_list(request):
    # Model.objects.all()
    posts = Post.objects.all()
    context = {
        'posts': posts,
        'title': 'Posts',
    }
    return render(request, 'post_list.html', context)

def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'New post created')
            return redirect('post_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = PostForm()
    return render(request, 'post_form.html', {'form': form})

def post_view(request, pk):
    # post = get_object_or_404(Post, pk=pk)
    post = Post.objects.get(pk=pk)
    return render(request, 'post_view.html', {'post': post})

def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated')
            return redirect('post_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = PostForm(instance=post)
    return render(request, 'post_form.html', {'form': form})


def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        messages.success(request, f"Post `{post.title}` was deleted")
        return redirect('post_list')
    return render(request, 'post_confirm_delete.html', {'post': post})

def post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all().order_by('-created_at')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            messages.success(request, 'Your comment has been added!')
            return redirect('post_view', pk=post.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CommentForm()

    context = {
        'post': post,
        'comments': comments,
        'form': form,
    }
    return render(request, 'post_view.html', context)


def home(request):
    context = {
        'title': 'home',
        'features': [
            'Ivy Peñaranda', 'BSIT-3B', 'penarandaivy18@gmail.com'
        ],
    }
    return render(request, 'home.html', context)

def books_list(request):
    books = Book.objects.all().select_related('author').prefetch_related('categories').order_by('title')
    categories = Category.objects.all().order_by('name')

    context = {
        'books': books,
        'categories': categories,
        'page_title': 'Library Catalog Overview'
    }
    return render(request, 'books_list.html', context)

def announcement(request):
    context = {
        'title': 'announcement',
        'featured': [
            'Dancer kunohay', ' ok nato',
        ],
    }
    return render(request, 'announcement.html', context)

def gallery(request):
    images = [
        'dance.jpg', 'ivy.jpg',  'wattpad.jpg',  
    ]
    return render(request, 'gallery.html', {'images': images})
