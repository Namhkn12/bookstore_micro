import requests

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import ListAPIView

from .models import Category
from .serializers import CategorySerializer


BOOK_SERVICE_URL = "http://book-service:8000/books/"
REVIEW_SERVICE_URL = "http://comment-rate-service:8000/reviews/"

class CategoryListView(ListAPIView):

    queryset = Category.objects.all()

    serializer_class = CategorySerializer
    
class BookCatalogView(APIView):

    def get(self, request):

        books = requests.get(BOOK_SERVICE_URL).json()

        return Response(books)
    
class SearchBookView(APIView):

    def get(self, request):

        keyword = request.GET.get("q", "")

        books = requests.get(BOOK_SERVICE_URL).json()

        results = []

        for book in books:
            if keyword.lower() in book["title"].lower():
                results.append(book)

        return Response(results)
    
class BookDetailView(APIView):

    def get(self, request, book_id):

        book = requests.get(
            f"{BOOK_SERVICE_URL}{book_id}/"
        ).json()

        reviews = requests.get(
            f"{REVIEW_SERVICE_URL}book/{book_id}/"
        ).json()

        avg_rating = 0

        if reviews:
            avg_rating = sum(r["rating"] for r in reviews) / len(reviews)

        return Response({
            "book": book,
            "rating": avg_rating,
            "reviews": reviews
        })
