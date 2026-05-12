from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('writers/', views.writers, name='writers'),

    path('writers/<str:writer_name>/', views.writer_detail, name='writer_detail'),

    path(
        'writers/<str:writer_name>/<str:book_name>/',
        views.writer_book_detail,
        name='writer_book_detail'
    ),

    path('books/', views.books, name='books'),

    path('books/<int:place>/', views.book_place, name='book_place'),
]