from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('article/<uuid:article_id>/', views.article_detail, name='article_detail'),
    path('category/<slug:slug>/', views.category_view, name='category'),
    path('bookmarks/', views.bookmarks, name='bookmarks'),
    path('profile/', views.profile, name='profile'),
    path('toggle-bookmark/<uuid:article_id>/', views.toggle_bookmark, name='toggle_bookmark'),
    path('toggle-like/<uuid:article_id>/', views.toggle_like, name='toggle_like'),
    path('accounts/register/', views.register_view, name='register'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),
]
