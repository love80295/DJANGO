from django.urls import path
from book import views
urlpatterns = [
    path('books/', views.book_list, name='book-list'),
    path('book/new/' , views.create_book , name='book-create'),
    path('book/<int:pk>/' , views.book_detail , name = 'book-detail'),
    path('book/<int:pk>/edit/' , views.book_update, name = 'book-update'),
    path('book/<int:pk>/delete/' , views.book_delete, name = 'book-delete'),
]