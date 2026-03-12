import requests

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView
from rest_framework.generics import ListAPIView


from .models import Order, OrderItem
from .serializers import OrderSerializer


CART_SERVICE = "http://cart-service:8000/cart/"
PAY_SERVICE = "http://pay-service:8000/pay/"
SHIP_SERVICE = "http://ship-service:8000/ship/"


class CheckoutView(APIView):

    def post(self, request):

        cart_id = request.data.get("cart_id")
        customer_id = request.data.get("customer_id")

        # get cart
        cart = requests.get(f"{CART_SERVICE}{cart_id}/").json()

        items = cart["items"]

        total = 0

        for item in items:
            total += float(item["price"]) * item["quantity"]

        order = Order.objects.create(
            customer_id=customer_id,
            total_price=total
        )

        for item in items:

            OrderItem.objects.create(
                order=order,
                book_id=item["book_id"],
                quantity=item["quantity"],
                price=item["price"]
            )

        # call pay service
        payment = requests.post(
            PAY_SERVICE,
            json={
                "order_id": order.id,
                "amount": total
            }
        ).json()

        # call ship service
        requests.post(
            SHIP_SERVICE,
            json={
                "order_id": order.id,
                "customer_id": customer_id
            }
        )

        return Response({
            "order_id": order.id,
            "payment": payment
        })
        
class OrderDetailView(RetrieveAPIView):

    queryset = Order.objects.all()

    serializer_class = OrderSerializer
    
class OrderListView(ListAPIView):

    queryset = Order.objects.all()

    serializer_class = OrderSerializer