from django.urls import path
from .views import ShipmentListCreate, ShipmentDetail, ShipmentByOrder

urlpatterns = [
    path('shipments/', ShipmentListCreate.as_view(), name='shipment-list-create'),
    path('shipments/<int:pk>/', ShipmentDetail.as_view(), name='shipment-detail'),
    path('shipments/order/<int:order_id>/', ShipmentByOrder.as_view(), name='shipment-by-order'),
]
