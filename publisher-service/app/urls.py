from django.urls import path
from .views import PublisherListCreate, PublisherDetail

urlpatterns = [
    path('publishers/', PublisherListCreate.as_view(), name='publisher-list-create'),
    path('publishers/<int:pk>/', PublisherDetail.as_view(), name='publisher-detail'),
]
