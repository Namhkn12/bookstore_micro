from django.db import models

class Publisher(models.Model):

    name = models.CharField(max_length=255)

    address = models.CharField(max_length=255, blank=True)

    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.name

class Category(models.Model):

    name = models.CharField(max_length=255)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Book(models.Model):

    title = models.CharField(max_length=255)

    author = models.CharField(max_length=255)

    description = models.TextField(blank=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    stock = models.IntegerField(default=0)

    isbn = models.CharField(max_length=50, unique=True)
    
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.SET_NULL,
        null=True,
        related_name="books"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name="books"
    )

    published_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
