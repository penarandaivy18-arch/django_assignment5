
from django.urls import path
from pages import views

urlpatterns = [
    path('', views.home, name='home'),  
    path('announcement/', views.announcement, name='announcement'),
    path('gallery/', views.gallery, name='gallery'),
    path('book_list', views.books_list, name='books_list'),
    path('posts/', views.post_list, name='post_list'),
    path('posts/new/', views.post_create, name='post_create'),
    path('posts/<int:pk>/view/', views.post_view, name='post_view'),
    path('posts/<int:pk>/edit/', views.post_update, name='post_update'),
    path('posts/<int:pk>/delete/', views.post_delete, name='post_delete'),
]
