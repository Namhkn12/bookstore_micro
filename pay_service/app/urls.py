from django.urls import path
from .views import *

urlpatterns = [

    path("", ProcessPaymentView.as_view()),

    path("list/", PaymentListView.as_view()),

    path("<int:pk>/", PaymentDetailView.as_view()),

]