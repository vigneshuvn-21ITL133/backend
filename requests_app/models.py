from django.db import models
from django.conf import settings
from donations.models import Donation


class FoodRequest(models.Model):

    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
        ("completed", "Completed"),
    )

    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="food_requests"
    )

    donation = models.ForeignKey(
        Donation,
        on_delete=models.CASCADE,
        related_name="requests"
    )

    quantity_requested = models.PositiveIntegerField()

    pickup_date = models.DateField()

    pickup_time = models.TimeField()

    note = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Request #{self.id} - {self.requester.username}"