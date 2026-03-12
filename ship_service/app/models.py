from django.db import models


class Shipment(models.Model):

    order_id = models.IntegerField()

    customer_id = models.IntegerField()

    address = models.TextField()

    status = models.CharField(
        max_length=50,
        default="processing"
    )

    shipping_method = models.CharField(
        max_length=50,
        default="standard"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Shipment for Order {self.order_id}"
