import requests

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import ListAPIView

from .models import Manager
from .serializers import ManagerSerializer

class ManagerCreateView(APIView):

    def post(self, request):

        manager = Manager.objects.create(
            name=request.data["name"],
            email=request.data["email"],
            password=request.data["password"]
        )

        return Response({
            "manager_id": manager.id
        })
        
class ManagerListView(ListAPIView):

    queryset = Manager.objects.all()

    serializer_class = ManagerSerializer
    
ORDER_SERVICE = "http://order-service:8000/orders/"
class SystemStatsView(APIView):

    def get(self, request):

        orders = requests.get(ORDER_SERVICE).json()

        total_orders = len(orders)

        revenue = 0

        for order in orders:
            revenue += float(order["total_price"])

        return Response({
            "total_orders": total_orders,
            "total_revenue": revenue
        })
