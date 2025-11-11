from django.urls import path
from . import swagger_api_views

urlpatterns = [
    path('books/', swagger_api_views.book_list, name='book-list'),
    path('books/create/', swagger_api_views.create_book, name='create-book'),
    path('books/<int:pk>/', swagger_api_views.book_detail, name='book-detail'),
    path('books/<int:pk>/update/', swagger_api_views.update_book, name='update-book'),
    path('books/<int:pk>/partial-update/', swagger_api_views.partial_update_book, name='partial-update-book'),
    path('books/<int:pk>/delete/', swagger_api_views.delete_book, name='delete-book'),
    path('books/<int:pk>/toggle-like/', swagger_api_views.toggle_like, name='toggle-like'),
    path('books/search/<str:keyword>/', swagger_api_views.search_book, name='search-book'),
    path('books/latest/', swagger_api_views.book_latest, name='book-latest'),
    path('books/count/', swagger_api_views.news_count, name='book-count'),
    path('books/delete-all/', swagger_api_views.delete_all_news, name='delete-all-books'),
]
