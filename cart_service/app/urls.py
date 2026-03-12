from django.urls import path
from .views import *

urlpatterns = [

    path("create/", CreateCartView.as_view()),

    path("<int:pk>/", CartDetailView.as_view()),

    path("add/", AddToCartView.as_view()),

    path("item/<int:pk>/update/", UpdateCartItemView.as_view()),

    path("item/<int:pk>/delete/", RemoveCartItemView.as_view()),

]