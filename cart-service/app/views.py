from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer


class CartListCreate(APIView):
    def get(self, request):
        carts = Cart.objects.all()
        serializer = CartSerializer(carts, many=True)
        return Response(serializer.data)

    def post(self, request):
        customer_id = request.data.get('customer_id')
        if customer_id is None:
            return Response({'error': 'customer_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        cart, _ = Cart.objects.get_or_create(customer_id=customer_id)
        return Response(CartSerializer(cart).data, status=status.HTTP_201_CREATED)


class ViewCart(APIView):
    def get(self, request, customer_id):
        cart, _ = Cart.objects.get_or_create(customer_id=customer_id)
        items = CartItem.objects.filter(cart=cart)
        return Response({
            'id': cart.id,
            'customer_id': cart.customer_id,
            'items': CartItemSerializer(items, many=True).data
        })


class AddCartItem(APIView):
    def post(self, request):
        customer_id = request.data.get('customer_id')
        book_id = request.data.get('book_id')
        quantity = int(request.data.get('quantity', 1))

        if customer_id is None or book_id is None:
            return Response({'error': 'customer_id and book_id are required'}, status=status.HTTP_400_BAD_REQUEST)
        if quantity <= 0:
            return Response({'error': 'quantity must be greater than 0'}, status=status.HTTP_400_BAD_REQUEST)

        cart, _ = Cart.objects.get_or_create(customer_id=customer_id)
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            book_id=book_id,
            defaults={'quantity': quantity}
        )

        if not created:
            item.quantity += quantity
            item.save()

        return Response(CartItemSerializer(item).data, status=status.HTTP_201_CREATED)


class UpdateCartItem(APIView):
    def put(self, request, customer_id, book_id):
        quantity = int(request.data.get('quantity', 1))
        if quantity <= 0:
            return Response({'error': 'quantity must be greater than 0'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            cart = Cart.objects.get(customer_id=customer_id)
            item = CartItem.objects.get(cart=cart, book_id=book_id)
        except (Cart.DoesNotExist, CartItem.DoesNotExist):
            return Response({'error': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)

        item.quantity = quantity
        item.save()
        return Response(CartItemSerializer(item).data)


class RemoveCartItem(APIView):
    def delete(self, request, customer_id, book_id):
        try:
            cart = Cart.objects.get(customer_id=customer_id)
            item = CartItem.objects.get(cart=cart, book_id=book_id)
        except (Cart.DoesNotExist, CartItem.DoesNotExist):
            return Response({'error': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)

        item.delete()
        return Response({'success': True}, status=status.HTTP_200_OK)