import requests
from rest_framework.views import APIView
from rest_framework.generics import RetrieveAPIView
from rest_framework.response import Response

from cart_service.app.serializers import CartSerializer

from .models import Cart, CartItem


class CreateCartView(APIView):

    def post(self, request):

        customer_id = request.data.get("customer_id")

        cart = Cart.objects.create(customer_id=customer_id)

        return Response({
            "cart_id": cart.id
        })
        
class CartDetailView(RetrieveAPIView):

    queryset = Cart.objects.all()

    serializer_class = CartSerializer

BOOK_SERVICE_URL = "http://book-service:8000/books/"


class AddToCartView(APIView):

    def post(self, request):

        cart_id = request.data.get("cart_id")
        book_id = request.data.get("book_id")
        quantity = request.data.get("quantity")

        cart = Cart.objects.get(id=cart_id)

        # call book service
        book = requests.get(f"{BOOK_SERVICE_URL}{book_id}").json()

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            book_id=book_id,
            defaults={
                "quantity": quantity,
                "price": book["price"]
            }
        )

        if not created:
            item.quantity += quantity
            item.save()

        return Response({"message": "Book added to cart"})
    
class UpdateCartItemView(APIView):

    def put(self, request, pk):

        quantity = request.data.get("quantity")

        item = CartItem.objects.get(id=pk)

        item.quantity = quantity
        item.save()

        return Response({"message": "updated"})
    
class RemoveCartItemView(APIView):

    def delete(self, request, pk):

        item = CartItem.objects.get(id=pk)

        item.delete()

        return Response({"message": "item removed"})