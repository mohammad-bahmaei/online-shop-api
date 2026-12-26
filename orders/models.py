from django.db import models
from django.conf import settings

class Order(models.Model):

    STATUS_CHOICES = [
        ("pending", "در انتطار پرداخت"),
        ("paid", "پرداخت شده"),
        ("processing", "در حال اماده سازی"),
        ("shipped", "در حال ارسال"),
        ("delivered", "تحویل شده"),
        ("cancelled", "لغو شده"),

    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="orders")
    address = models.ForeignKey("users.Address", on_delete=models.PROTECT, related_name="orders")
    total_price = models.PositiveBigIntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order {self.id} - {self.user}"