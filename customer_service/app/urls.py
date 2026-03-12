from django.urls import path
from .views import *

urlpatterns = [

    path("register/", CustomerRegisterView.as_view()),

    path("", CustomerListView.as_view()),

    path("<int:pk>/", CustomerDetailView.as_view()),

    path("<int:pk>/update/", CustomerUpdateView.as_view()),

]