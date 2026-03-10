from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Shipment
from .serializers import ShipmentSerializer
from datetime import timedelta
from django.utils import timezone
import uuid

class ShipmentListCreate(APIView):
    def get(self, request):
        shipments = Shipment.objects.all()
        serializer = ShipmentSerializer(shipments, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        order_id = request.data.get('order_id')
        customer_id = request.data.get('customer_id')
        method = request.data.get('method', 'standard')
        
        shipment = Shipment.objects.create(
            order_id=order_id,
            customer_id=customer_id,
            method=method,
            tracking_number=f"TRACK-{uuid.uuid4().hex[:10].upper()}"
        )
        
        # Calculate estimated delivery based on method
        days = {'standard': 5, 'express': 2, 'overnight': 1}.get(method, 5)
        shipment.estimated_delivery = timezone.now().date() + timedelta(days=days)
        shipment.save()
        
        serializer = ShipmentSerializer(shipment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class ShipmentDetail(APIView):
    def get(self, request, pk):
        try:
            shipment = Shipment.objects.get(pk=pk)
            serializer = ShipmentSerializer(shipment)
            return Response(serializer.data)
        except Shipment.DoesNotExist:
            return Response({'error': 'Shipment not found'}, status=status.HTTP_404_NOT_FOUND)
    
    def put(self, request, pk):
        try:
            shipment = Shipment.objects.get(pk=pk)
            serializer = ShipmentSerializer(shipment, data=request.data, partial=True)
            if serializer.is_valid():
                if request.data.get('status') == 'delivered':
                    shipment.delivered_date = timezone.now().date()
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Shipment.DoesNotExist:
            return Response({'error': 'Shipment not found'}, status=status.HTTP_404_NOT_FOUND)

class ShipmentByOrder(APIView):
    def get(self, request, order_id):
        try:
            shipment = Shipment.objects.get(order_id=order_id)
            serializer = ShipmentSerializer(shipment)
            return Response(serializer.data)
        except Shipment.DoesNotExist:
            return Response({'error': 'Shipment not found'}, status=status.HTTP_404_NOT_FOUND)
