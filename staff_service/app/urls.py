from django.urls import path
from .views import *

urlpatterns = [

    path("create/", CreateStaffView.as_view()),

    path("", StaffListView.as_view()),

    path("books/add/", AddBookView.as_view()),

    path("books/<int:book_id>/update/", UpdateBookView.as_view()),

    path("books/<int:book_id>/delete/", DeleteBookView.as_view()),

]