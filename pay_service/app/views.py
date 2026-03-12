from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView
from rest_framework.generics import ListAPIView

from pay_service.app.serializers import PaymentSerializer

from .models import Payment


class ProcessPaymentView(APIView):

    def post(self, request):

        order_id = request.data.get("order_id")
        amount = request.data.get("amount")
        method = request.data.get("method", "credit_card")

        payment = Payment.objects.create(
            order_id=order_id,
            amount=amount,
            payment_method=method,
            status="paid"   # giả lập thanh toán thành công
        )

        return Response({
            "payment_id": payment.id,
            "status": payment.status
        })
        
class PaymentDetailView(RetrieveAPIView):

    queryset = Payment.objects.all()

    serializer_class = PaymentSerializer
    
class PaymentListView(ListAPIView):

    queryset = Payment.objects.all()

    serializer_class = PaymentSerializer
