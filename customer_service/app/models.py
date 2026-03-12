from django.db import models

class Job(models.Model):

    name = models.CharField(max_length=255)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Customer(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    password = models.CharField(max_length=255)
    
    job = models.ForeignKey(
        Job,
        on_delete=models.SET_NULL,
        null=True,
        related_name="customers"
    )
    
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Address(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="addresses"
    )

    house_number = models.CharField(max_length=50)
    street = models.CharField(max_length=255)
    ward = models.CharField(max_length=255)
    province = models.CharField(max_length=255)

    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.house_number}, {self.street}, {self.ward}, {self.province}"