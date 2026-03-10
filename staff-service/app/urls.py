from django.urls import path
from .views import StaffListCreate, StaffDetail

urlpatterns = [
    path('staffs/', StaffListCreate.as_view(), name='staff-list-create'),
    path('staffs/<int:pk>/', StaffDetail.as_view(), name='staff-detail'),
]
