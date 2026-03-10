from django.urls import path
from .views import RecommendationsForCustomer, GenerateRecommendations, TopRecommendations

urlpatterns = [
    path('recommendations/customer/<int:customer_id>/', RecommendationsForCustomer.as_view(), name='customer-recommendations'),
    path('recommendations/generate/', GenerateRecommendations.as_view(), name='generate-recommendations'),
    path('recommendations/top/', TopRecommendations.as_view(), name='top-recommendations'),
]
