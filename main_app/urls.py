from django.urls import path
from . import views 

urlpatterns = [
    path('accounts/sign-up/', views.signup, name='sign-up'),
    path('', views.home, name='home'),
    path('books/', views.BookList.as_view(), name='book-index'),
    path('books/create/', views.BookCreate.as_view(), name='book-create'),
    path('books/<int:pk>/', views.BookDetail.as_view(), name='book-detail'),
    path('books/<int:pk>/edit/', views.BookUpdate.as_view(), name='book-update'),
    path('books/<int:pk>/delete/', views.BookDelete.as_view(), name='book-delete'),
]

