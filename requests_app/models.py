from django.db import models
from django.conf import settings


class Pickup(models.Model):

    STATUS_CHOICES = (
        ("scheduled", "Scheduled"),
        ("ongoing", "Ongoing"),
        ("completed", "Completed"),
    )

    request = models.ForeignKey(
        "requests_app.FoodRequest",
        on_delete=models.CASCADE
    )

    volunteer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    pickup_address = models.TextField()

    pickup_time = models.DateTimeField()

    delivery_time = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="scheduled"
    )

    def __str__(self):
        return f"Pickup #{self.id}"