from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderItemSerializer
import requests

PAYMENT_SERVICE_URL = "http://pay-service:8000"
SHIPPING_SERVICE_URL = "http://ship-service:8000"

class OrderListCreate(APIView):
    def get(self, request):
        customer_id = request.query_params.get('customer_id')
        if customer_id:
            orders = Order.objects.filter(customer_id=customer_id)
        else:
            orders = Order.objects.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        customer_id = request.data.get('customer_id')
        items = request.data.get('items', [])
        
        order = Order.objects.create(customer_id=customer_id)
        
        for item in items:
            OrderItem.objects.create(
                order=order,
                book_id=item.get('book_id'),
                quantity=item.get('quantity'),
                price=item.get('price')
            )
        
        total = sum(item['price'] * item['quantity'] for item in items)
        order.total_price = total
        order.save()
        
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class OrderDetail(APIView):
    def get(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
            serializer = OrderSerializer(order)
            return Response(serializer.data)
        except Order.DoesNotExist:
            return Response({'error': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
            new_status = request.data.get('status')
            if new_status:
                order.status = new_status
                order.save()
            serializer = OrderSerializer(order)
            return Response(serializer.data)
        except Order.DoesNotExist:
            return Response({'error': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)

class OrderCheckout(APIView):
    def post(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
            payment_method = request.data.get('payment_method')
            shipping_method = request.data.get('shipping_method')
            
            order.payment_method = payment_method
            order.shipping_method = shipping_method
            order.save()
            
            # Call payment service
            try:
                pay_response = requests.post(
                    f"{PAYMENT_SERVICE_URL}/api/payments/",
                    json={
                        'order_id': order.id,
                        'amount': float(order.total_price),
                        'method': payment_method
                    }
                )
                if pay_response.status_code == 201:
                    order.status = 'paid'
            except:
                pass
            
            # Call shipping service
            try:
                ship_response = requests.post(
                    f"{SHIPPING_SERVICE_URL}/api/shipments/",
                    json={
                        'order_id': order.id,
                        'customer_id': order.customer_id,
                        'method': shipping_method
                    }
                )
            except:
                pass
            
            order.save()
            serializer = OrderSerializer(order)
            return Response(serializer.data)
        except Order.DoesNotExist:
            return Response({'error': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)
