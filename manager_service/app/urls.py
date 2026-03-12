from django.urls import path
from .views import *

urlpatterns = [

    path("create/", ManagerCreateView.as_view()),

    path("", ManagerListView.as_view()),

    path("stats/", SystemStatsView.as_view()),

]