from django.urls import path
from .views import CartListCreate, ViewCart, AddCartItem, UpdateCartItem, RemoveCartItem

urlpatterns = [
    path('carts/', CartListCreate.as_view(), name='cart-create'),
    path('carts/<int:customer_id>/', ViewCart.as_view(), name='cart-view'),
    path('carts/add-item/', AddCartItem.as_view(), name='cart-add-item'),
    path('carts/<int:customer_id>/<int:book_id>/', UpdateCartItem.as_view(), name='cart-update-item'),
    path('carts/<int:customer_id>/<int:book_id>/remove/', RemoveCartItem.as_view(), name='cart-remove-item'),
]