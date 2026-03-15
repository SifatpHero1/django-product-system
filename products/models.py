from django.db import models
from django.utils import timezone

class Product(models.Model):
    product_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    status = models.CharField(max_length=20, choices=[
        ('Draft', 'Draft'),
        ('Approved', 'Approved')
    ], default='Draft')
    last_updated = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.product_id} - {self.name}"
