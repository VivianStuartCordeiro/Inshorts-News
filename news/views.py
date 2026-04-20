from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.http import JsonResponse
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Article, Category, Bookmark, Like, UserPreference
import json


def home(request):
    category_slug = request.GET.get('category', 'all')
    query = request.GET.get('q', '')

    articles = Article.objects.filter(is_published=True).select_related('category', 'author')

    if category_slug and category_slug != 'all':
        articles = articles.filter(category__slug=category_slug)

    if query:
        articles = articles.filter(
            Q(title__icontains=query) |
            Q(short_description__icontains=query) |
            Q(source_name__icontains=query)
        )

    categories = Category.objects.all()
    featured = Article.objects.filter(is_published=True, is_featured=True).first()

    paginator = Paginator(articles, 20)
    page = request.GET.get('page', 1)
    articles_page = paginator.get_page(page)

    # Get user bookmarks and likes
    user_bookmarks = set()
    user_likes = set()
    if request.user.is_authenticated:
        user_bookmarks = set(
            Bookmark.objects.filter(user=request.user).values_list('article_id', flat=True)
        )
        user_likes = set(
            Like.objects.filter(user=request.user).values_list('article_id', flat=True)
        )

    context = {
        'articles': articles_page,
        'categories': categories,
        'active_category': category_slug,
        'featured': featured,
        'query': query,
        'user_bookmarks': user_bookmarks,
        'user_likes': user_likes,
    }
    return render(request, 'news/home.html', context)


def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id, is_published=True)
    article.increment_views()

    related = Article.objects.filter(
        category=article.category,
        is_published=True
    ).exclude(id=article.id)[:4]

    is_bookmarked = False
    is_liked = False
    if request.user.is_authenticated:
        is_bookmarked = Bookmark.objects.filter(user=request.user, article=article).exists()
        is_liked = Like.objects.filter(user=request.user, article=article).exists()

    context = {
        'article': article,
        'related': related,
        'is_bookmarked': is_bookmarked,
        'is_liked': is_liked,
        'likes_count': article.likes.count(),
    }
    return render(request, 'news/article_detail.html', context)


@login_required
@require_POST
def toggle_bookmark(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    bookmark, created = Bookmark.objects.get_or_create(user=request.user, article=article)
    if not created:
        bookmark.delete()
        return JsonResponse({'bookmarked': False})
    return JsonResponse({'bookmarked': True})


@login_required
@require_POST
def toggle_like(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    like, created = Like.objects.get_or_create(user=request.user, article=article)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True
    count = article.likes.count()
    return JsonResponse({'liked': liked, 'count': count})


@login_required
def bookmarks(request):
    user_bookmarks = Bookmark.objects.filter(user=request.user).select_related('article', 'article__category')
    return render(request, 'news/bookmarks.html', {'bookmarks': user_bookmarks})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserPreference.objects.create(user=user)
            login(request, user)
            messages.success(request, f'Welcome to Inshorts, {user.username}!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect(request.GET.get('next', 'home'))
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def profile(request):
    user = request.user
    bookmarks_count = Bookmark.objects.filter(user=user).count()
    likes_count = Like.objects.filter(user=user).count()
    recent_bookmarks = Bookmark.objects.filter(user=user).select_related('article')[:5]

    context = {
        'bookmarks_count': bookmarks_count,
        'likes_count': likes_count,
        'recent_bookmarks': recent_bookmarks,
    }
    return render(request, 'news/profile.html', context)


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    articles = Article.objects.filter(category=category, is_published=True)
    categories = Category.objects.all()

    paginator = Paginator(articles, 20)
    page = request.GET.get('page', 1)
    articles_page = paginator.get_page(page)

    user_bookmarks = set()
    user_likes = set()
    if request.user.is_authenticated:
        user_bookmarks = set(Bookmark.objects.filter(user=request.user).values_list('article_id', flat=True))
        user_likes = set(Like.objects.filter(user=request.user).values_list('article_id', flat=True))

    return render(request, 'news/home.html', {
        'articles': articles_page,
        'categories': categories,
        'active_category': slug,
        'active_category_obj': category,
        'user_bookmarks': user_bookmarks,
        'user_likes': user_likes,
    })
