import requests

from rest_framework.views import APIView
from rest_framework.response import Response


SERVICES = {
    "customers": "http://customer-service:8000",
    "catalog": "http://catalog-service:8000",
    "cart": "http://cart-service:8000",
    "orders": "http://order-service:8000",
    "pay": "http://pay-service:8000",
    "ship": "http://ship-service:8000",
    "reviews": "http://comment-rate-service:8000"
}


class ProxyView(APIView):

    def dispatch(self, request, service, path=""):

        base_url = SERVICES.get(service)

        if not base_url:
            return Response({"error": "Service not found"}, status=404)

        url = f"{base_url}/{service}/{path}"

        response = requests.request(
            method=request.method,
            url=url,
            json=request.data,
            params=request.query_params
        )

        return Response(response.json(), status=response.status_code)
