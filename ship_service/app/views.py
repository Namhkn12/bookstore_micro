from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView
from rest_framework.generics import ListAPIView

from ship_service.app.serializers import ShipmentSerializer

from .models import Shipment


class CreateShipmentView(APIView):

    def post(self, request):

        order_id = request.data.get("order_id")
        customer_id = request.data.get("customer_id")
        address = request.data.get("address")

        shipment = Shipment.objects.create(
            order_id=order_id,
            customer_id=customer_id,
            address=address,
            status="processing"
        )

        return Response({
            "shipment_id": shipment.id,
            "status": shipment.status
        })
        
class ShipmentDetailView(RetrieveAPIView):

    queryset = Shipment.objects.all()

    serializer_class = ShipmentSerializer

class ShipmentListView(ListAPIView):

    queryset = Shipment.objects.all()

    serializer_class = ShipmentSerializer
