from django.urls import path
from .views import *

urlpatterns = [

    path("", CreateShipmentView.as_view()),

    path("list/", ShipmentListView.as_view()),

    path("<int:pk>/", ShipmentDetailView.as_view()),

]