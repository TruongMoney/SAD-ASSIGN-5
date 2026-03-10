from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Recommendation
from .serializers import RecommendationSerializer
import requests
import os
from collections import Counter

ORDER_SERVICE_URL = os.environ.get('ORDER_SERVICE_URL', 'http://order-service:8000')
BOOK_SERVICE_URL = os.environ.get('BOOK_SERVICE_URL', 'http://book-service:8000')


def _get_customer_purchased_book_ids(customer_id):
    """Return set of book_ids the customer has already bought."""
    try:
        resp = requests.get(
            f"{ORDER_SERVICE_URL}/api/orders/?customer_id={customer_id}", timeout=5
        )
        orders = resp.json() if resp.status_code == 200 else []
    except Exception:
        orders = []
    purchased = set()
    for order in orders:
        for item in order.get('items', []):
            purchased.add(item['book_id'])
    return purchased


def _get_all_orders():
    """Return list of all orders."""
    try:
        resp = requests.get(f"{ORDER_SERVICE_URL}/api/orders/", timeout=5)
        return resp.json() if resp.status_code == 200 else []
    except Exception:
        return []


def _get_all_book_ids():
    """Return list of valid book ids from book-service."""
    try:
        resp = requests.get(f"{BOOK_SERVICE_URL}/app/books/", timeout=5)
        books = resp.json() if resp.status_code == 200 else []
        return {b['id'] for b in books}
    except Exception:
        return set()


class RecommendationsForCustomer(APIView):
    def get(self, request, customer_id):
        recommendations = Recommendation.objects.filter(customer_id=customer_id).order_by('-score')
        serializer = RecommendationSerializer(recommendations, many=True)
        return Response(serializer.data)


class GenerateRecommendations(APIView):
    def post(self, request):
        customer_id = request.data.get('customer_id')
        if not customer_id:
            return Response({'error': 'customer_id required'}, status=status.HTTP_400_BAD_REQUEST)

        # Step 1: get books this customer has already purchased
        purchased = _get_customer_purchased_book_ids(customer_id)

        # Step 2: get all valid book ids
        all_book_ids = _get_all_book_ids()

        # Step 3: collaborative filtering — count how often each book appears
        # in orders from OTHER customers who bought the same books
        all_orders = _get_all_orders()

        # Build customer -> book_ids map
        customer_books = {}
        for order in all_orders:
            cid = str(order.get('customer_id'))
            if cid == str(customer_id):
                continue
            for item in order.get('items', []):
                bid = item['book_id']
                customer_books.setdefault(cid, set()).add(bid)

        # Find co-customers (bought at least one common book)
        candidate_counter = Counter()
        for cid, their_books in customer_books.items():
            if their_books & purchased:  # overlap
                for bid in their_books:
                    if bid not in purchased and bid in all_book_ids:
                        candidate_counter[bid] += 1

        # Fall back: popular books not yet purchased
        if not candidate_counter:
            for order in all_orders:
                for item in order.get('items', []):
                    bid = item['book_id']
                    if bid not in purchased and bid in all_book_ids:
                        candidate_counter[bid] += 1

        # Take top 5
        top_books = candidate_counter.most_common(5)

        # If still nothing (e.g. no orders at all), pick first 5 books from catalog
        if not top_books:
            top_books = [(bid, 1) for bid in list(all_book_ids - purchased)[:5]]

        # Persist
        Recommendation.objects.filter(customer_id=customer_id).delete()
        max_count = max((c for _, c in top_books), default=1)
        recommendations = []
        for book_id, count in top_books:
            score = round(min(count / max_count, 1.0), 2)
            rec = Recommendation.objects.create(
                customer_id=customer_id,
                recommended_book_id=book_id,
                score=score
            )
            recommendations.append(rec)

        serializer = RecommendationSerializer(recommendations, many=True)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class TopRecommendations(APIView):
    def get(self, request):
        limit = int(request.query_params.get('limit', 10))
        recommendations = Recommendation.objects.all()[:limit]
        serializer = RecommendationSerializer(recommendations, many=True)
        return Response(serializer.data)

