from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import ListAPIView

from comment_rate_service.app.serializers import ReviewSerializer

from .models import Review


class CreateReviewView(APIView):

    def post(self, request):

        book_id = request.data.get("book_id")
        customer_id = request.data.get("customer_id")
        rating = request.data.get("rating")
        comment = request.data.get("comment")

        review = Review.objects.create(
            book_id=book_id,
            customer_id=customer_id,
            rating=rating,
            comment=comment
        )

        return Response({
            "review_id": review.id,
            "message": "Review created"
        })
        
class BookReviewListView(ListAPIView):

    serializer_class = ReviewSerializer

    def get_queryset(self):
        book_id = self.kwargs["book_id"]
        return Review.objects.filter(book_id=book_id)

class CustomerReviewListView(ListAPIView):

    serializer_class = ReviewSerializer

    def get_queryset(self):
        customer_id = self.kwargs["customer_id"]
        return Review.objects.filter(customer_id=customer_id)