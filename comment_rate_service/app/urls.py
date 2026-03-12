from django.urls import path
from .views import *

urlpatterns = [

    path("create/", CreateReviewView.as_view()),

    path("book/<int:book_id>/", BookReviewListView.as_view()),

    path("customer/<int:customer_id>/", CustomerReviewListView.as_view()),

]