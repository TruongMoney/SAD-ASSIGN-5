from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Customer
from .serializers import CustomerSerializer
import requests
import os


CART_SERVICE_URL = os.environ.get('CART_SERVICE_URL', 'http://cart-service:8000')


class CustomerListCreate(APIView):
    def get(self, request):
        customers = Customer.objects.all()
        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        customer = serializer.save()

        try:
            requests.post(
                f'{CART_SERVICE_URL}/api/carts/',
                json={'customer_id': customer.id},
                timeout=5
            )
        except Exception:
            pass

        return Response(CustomerSerializer(customer).data, status=status.HTTP_201_CREATED)