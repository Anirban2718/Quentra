from django.shortcuts import get_object_or_404, redirect, render

from blogs.models import Blog, Category
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from uuid import uuid4

from .forms import AddUserForm, BlogPostForm, CategoryForm, EditUserForm
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User


def _require_staff(user):
    if not user.is_staff and not user.is_superuser:
        raise PermissionDenied


def _get_editable_post(request, pk):
    if request.user.is_superuser:
        return get_object_or_404(Blog, pk=pk)
    return get_object_or_404(Blog, pk=pk, author=request.user)


@login_required(login_url='login')
def dashboard(request):
    category_count = Category.objects.all().count()
    if request.user.is_superuser:
        blogs_count = Blog.objects.all().count()
    else:
        blogs_count = Blog.objects.filter(author=request.user).count()

    context = {
        'category_count': category_count,
        'blogs_count': blogs_count,
    }
    return render(request, 'dashboard/dashboard.html', context)


@login_required(login_url='login')
def categories(request):
    _require_staff(request.user)
    return render(request, 'dashboard/categories.html')


@login_required(login_url='login')
def add_category(request):
    _require_staff(request.user)
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categories')
    form = CategoryForm()
    context = {
        'form': form,
    }
    return render(request, 'dashboard/add_category.html', context)


@login_required(login_url='login')
def edit_category(request, pk):
    _require_staff(request.user)
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('categories')
    form = CategoryForm(instance=category)
    context = {
        'form': form,
        'category': category,
    }
    return render(request, 'dashboard/edit_category.html', context)


@login_required(login_url='login')
def delete_category(request, pk):
    _require_staff(request.user)
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('categories')


@login_required(login_url='login')
def posts(request):
    if request.user.is_superuser:
        posts = Blog.objects.all()
        page_title = 'All Posts'
    else:
        posts = Blog.objects.filter(author=request.user)
        page_title = 'My Posts'
    context = {
        'posts': posts,
        'page_title': page_title,
    }
    return render(request, 'dashboard/posts.html', context)


@login_required(login_url='login')
def add_post(request):
    form = BlogPostForm()
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False) # temporarily saving the form
            post.author = request.user
            post.slug = f"temp-{uuid4().hex}"
            post.save()
            title = form.cleaned_data['title']
            post.slug = slugify(title) + '-'+str(post.id)
            post.save()
            return redirect('posts')
        else:
            print('form is invalid')
            print(form.errors)
    context = {
        'form': form,
    }
    return render(request, 'dashboard/add_post.html', context)


@login_required(login_url='login')
def edit_post(request, pk):
    post = _get_editable_post(request, pk)
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save()
            title = form.cleaned_data['title']
            post.slug = slugify(title) + '-'+str(post.id)
            post.save()
            return redirect('posts')
    form = BlogPostForm(instance=post)
    context = {
        'form': form,
        'post': post
    }
    return render(request, 'dashboard/edit_post.html', context)


@login_required(login_url='login')
def delete_post(request, pk):
    post = _get_editable_post(request, pk)
    post.delete()
    return redirect('posts')


@login_required(login_url='login')
def users(request):
    _require_staff(request.user)
    users = User.objects.all()
    context = {
        'users': users,
    }
    return render(request, 'dashboard/users.html', context)


@login_required(login_url='login')
def add_user(request):
    _require_staff(request.user)
    if request.method == 'POST':
        form = AddUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users')
        else:
            print(form.errors)
    form = AddUserForm()
    context = {
        'form': form,
    }
    return render(request, 'dashboard/add_user.html', context)


@login_required(login_url='login')
def edit_user(request, pk):
    _require_staff(request.user)
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = EditUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('users')
    form = EditUserForm(instance=user)
    context = {
        'form': form,
    }
    return render(request, 'dashboard/edit_user.html', context)


@login_required(login_url='login')
def delete_user(request, pk):
    _require_staff(request.user)
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect('users')
