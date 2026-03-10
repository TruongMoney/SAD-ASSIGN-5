from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import requests
from django.conf import settings


def _build_service_url(service_base, resource, path=''):
    cleaned = (path or '').strip('/')
    if cleaned:
        return f"{service_base}/{resource}/{cleaned}/"
    return f"{service_base}/{resource}/"


def _safe_json(response):
    try:
        return response.json()
    except Exception:
        return {'error': response.text or 'Invalid upstream response'}

class HealthCheck(APIView):
    def get(self, request):
        """Check health of all services"""
        services_status = {}
        for service_name, service_url in settings.SERVICES.items():
            try:
                response = requests.get(f"{service_url}/", timeout=2)
                services_status[service_name] = 'online' if response.status_code < 500 else 'error'
            except:
                services_status[service_name] = 'offline'
        
        return Response({
            'gateway': 'online',
            'services': services_status
        })

class BookServiceProxy(APIView):
    def get(self, request, path=''):
        try:
            response = requests.get(_build_service_url(settings.SERVICES['book'], 'app/books', path), params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, path=''):
        try:
            response = requests.post(_build_service_url(settings.SERVICES['book'], 'app/books', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, path=''):
        try:
            response = requests.put(_build_service_url(settings.SERVICES['book'], 'app/books', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, path=''):
        try:
            response = requests.delete(_build_service_url(settings.SERVICES['book'], 'app/books', path))
            return Response(_safe_json(response) if response.content else {}, status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class CartServiceProxy(APIView):
    def get(self, request, path=''):
        try:
            response = requests.get(_build_service_url(settings.SERVICES['cart'], 'carts', path), params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def post(self, request, path=''):
        try:
            response = requests.post(_build_service_url(settings.SERVICES['cart'], 'carts', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, path=''):
        try:
            response = requests.put(_build_service_url(settings.SERVICES['cart'], 'carts', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, path=''):
        try:
            response = requests.delete(_build_service_url(settings.SERVICES['cart'], 'carts', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class CustomerServiceProxy(APIView):
    def get(self, request, path=''):
        try:
            response = requests.get(_build_service_url(settings.SERVICES['customer'], 'customers', path), params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def post(self, request, path=''):
        try:
            response = requests.post(_build_service_url(settings.SERVICES['customer'], 'customers', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class OrderServiceProxy(APIView):
    def get(self, request, path=''):
        try:
            response = requests.get(_build_service_url(settings.SERVICES['order'], 'api/orders', path), params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, path=''):
        try:
            response = requests.post(_build_service_url(settings.SERVICES['order'], 'api/orders', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, path=''):
        try:
            response = requests.put(_build_service_url(settings.SERVICES['order'], 'api/orders', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ReviewServiceProxy(APIView):
    def get(self, request, path=''):
        try:
            response = requests.get(_build_service_url(settings.SERVICES['comment_rate'], 'api/reviews', path), params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def post(self, request, path=''):
        try:
            response = requests.post(_build_service_url(settings.SERVICES['comment_rate'], 'api/reviews', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, path=''):
        try:
            response = requests.put(_build_service_url(settings.SERVICES['comment_rate'], 'api/reviews', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, path=''):
        try:
            response = requests.delete(_build_service_url(settings.SERVICES['comment_rate'], 'api/reviews', path))
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class BookRatingProxy(APIView):
    """Proxy for GET /api/books/<book_id>/rating/ -> comment-rate-service"""
    def get(self, request, book_id):
        try:
            url = f"{settings.SERVICES['comment_rate']}/api/books/{book_id}/rating/"
            response = requests.get(url, params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class RecommendationsServiceProxy(APIView):
    def get(self, request, path=''):
        try:
            response = requests.get(_build_service_url(settings.SERVICES['recommender'], 'api/recommendations', path), params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, path=''):
        try:
            response = requests.post(_build_service_url(settings.SERVICES['recommender'], 'api/recommendations', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PublisherServiceProxy(APIView):
    def get(self, request, path=''):
        try:
            response = requests.get(_build_service_url(settings.SERVICES['publisher'], 'api/publishers', path), params=request.query_params)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, path=''):
        try:
            response = requests.post(_build_service_url(settings.SERVICES['publisher'], 'api/publishers', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, path=''):
        try:
            response = requests.put(_build_service_url(settings.SERVICES['publisher'], 'api/publishers', path), json=request.data)
            return Response(_safe_json(response), status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, path=''):
        try:
            response = requests.delete(_build_service_url(settings.SERVICES['publisher'], 'api/publishers', path))
            return Response(_safe_json(response) if response.content else {}, status=response.status_code)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
