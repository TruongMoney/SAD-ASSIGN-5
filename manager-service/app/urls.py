from django.urls import path
from .views import ManagerListCreate, MetricsView

urlpatterns = [
    path('managers/', ManagerListCreate.as_view(), name='manager-list'),
    path('metrics/', MetricsView.as_view(), name='metrics'),
]
