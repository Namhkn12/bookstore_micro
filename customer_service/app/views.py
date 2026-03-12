import requests

from rest_framework import generics
from .models import Customer
from .serializers import CustomerSerializer

class CustomerListView(generics.ListAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class CustomerDetailView(generics.RetrieveAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class CustomerUpdateView(generics.UpdateAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

CART_SERVICE_URL = "http://cart-service:8000/cart/create/"

class CustomerRegisterView(generics.CreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def perform_create(self, serializer):
        customer = serializer.save()

        # call cart service
        try:
            requests.post(
                CART_SERVICE_URL,
                json={"customer_id": customer.id}
            )
        except:
            pass
