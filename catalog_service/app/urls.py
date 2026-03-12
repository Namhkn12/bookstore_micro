from django.urls import path
from .views import *

urlpatterns = [

    path("categories/", CategoryListView.as_view()),

    path("books/", BookCatalogView.as_view()),

    path("books/search/", SearchBookView.as_view()),

    path("books/<int:book_id>/", BookDetailView.as_view()),

]