import requests

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import ListAPIView

from .models import Staff
from .serializers import StaffSerializer


BOOK_SERVICE = "http://book-service:8000/books/"

class CreateStaffView(APIView):

    def post(self, request):

        staff = Staff.objects.create(
            name=request.data["name"],
            email=request.data["email"],
            password=request.data["password"]
        )

        return Response({
            "staff_id": staff.id
        })
        
class StaffListView(ListAPIView):

    queryset = Staff.objects.all()

    serializer_class = StaffSerializer
    
class AddBookView(APIView):

    def post(self, request):

        book = requests.post(
            BOOK_SERVICE + "create/",
            json=request.data
        ).json()

        return Response(book)
    
class UpdateBookView(APIView):

    def put(self, request, book_id):

        book = requests.put(
            f"{BOOK_SERVICE}{book_id}/update/",
            json=request.data
        ).json()

        return Response(book)
    
class DeleteBookView(APIView):

    def delete(self, request, book_id):

        requests.delete(
            f"{BOOK_SERVICE}{book_id}/delete/"
        )

        return Response({
            "message": "Book deleted"
        })
