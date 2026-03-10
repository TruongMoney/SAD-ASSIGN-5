from django.urls import path, re_path
from .views import (
    HealthCheck, BookServiceProxy, CartServiceProxy, CustomerServiceProxy,
    OrderServiceProxy, ReviewServiceProxy, BookRatingProxy, RecommendationsServiceProxy,
    PublisherServiceProxy
)

urlpatterns = [
    path('health/', HealthCheck.as_view(), name='health-check'),
    # Books — specific routes first to avoid shadowing
    re_path(r'^books/(?P<path>.*)/$', BookServiceProxy.as_view(), name='books-proxy'),
    re_path(r'^books/$', BookServiceProxy.as_view(), name='books-proxy-root'),
    # Book rating (served by comment-rate-service)
    path('books/<int:book_id>/rating/', BookRatingProxy.as_view(), name='book-rating-proxy'),
    re_path(r'^carts/(?P<path>.*)/$', CartServiceProxy.as_view(), name='carts-proxy'),
    re_path(r'^carts/$', CartServiceProxy.as_view(), name='carts-proxy-root'),
    re_path(r'^customers/(?P<path>.*)/$', CustomerServiceProxy.as_view(), name='customers-proxy'),
    re_path(r'^customers/$', CustomerServiceProxy.as_view(), name='customers-proxy-root'),
    re_path(r'^orders/(?P<path>.*)/$', OrderServiceProxy.as_view(), name='orders-proxy'),
    re_path(r'^orders/$', OrderServiceProxy.as_view(), name='orders-proxy-root'),
    re_path(r'^reviews/(?P<path>.*)/$', ReviewServiceProxy.as_view(), name='reviews-proxy'),
    re_path(r'^reviews/$', ReviewServiceProxy.as_view(), name='reviews-proxy-root'),
    # Recommendations
    re_path(r'^recommendations/(?P<path>.*)/$', RecommendationsServiceProxy.as_view(), name='recommendations-proxy'),
    re_path(r'^recommendations/$', RecommendationsServiceProxy.as_view(), name='recommendations-proxy-root'),
    # Publishers
    re_path(r'^publishers/(?P<path>.*)/$', PublisherServiceProxy.as_view(), name='publishers-proxy'),
    re_path(r'^publishers/$', PublisherServiceProxy.as_view(), name='publishers-proxy-root'),
]
