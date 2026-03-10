from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Publisher
from .serializers import PublisherSerializer


class PublisherListCreate(APIView):
    def get(self, request):
        publishers = Publisher.objects.all().order_by('name')
        serializer = PublisherSerializer(publishers, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PublisherSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PublisherDetail(APIView):
    def get(self, request, pk):
        try:
            pub = Publisher.objects.get(pk=pk)
            return Response(PublisherSerializer(pub).data)
        except Publisher.DoesNotExist:
            return Response({'error': 'Publisher not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        try:
            pub = Publisher.objects.get(pk=pk)
            serializer = PublisherSerializer(pub, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Publisher.DoesNotExist:
            return Response({'error': 'Publisher not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        try:
            pub = Publisher.objects.get(pk=pk)
            pub.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Publisher.DoesNotExist:
            return Response({'error': 'Publisher not found'}, status=status.HTTP_404_NOT_FOUND)
