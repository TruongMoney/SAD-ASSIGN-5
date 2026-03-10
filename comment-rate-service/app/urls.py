from django.urls import path
from .views import ReviewListCreate, ReviewDetail, BookRating

urlpatterns = [
    path('reviews/', ReviewListCreate.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
    path('books/<int:book_id>/rating/', BookRating.as_view(), name='book-rating'),
]
