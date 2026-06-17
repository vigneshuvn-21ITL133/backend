
# Create your models here.
from django.db import models
from django.conf import settings
from requests_app.models import FoodRequest as Request

class Pickup(models.Model):

    STATUS_CHOICES = (
        ("scheduled","Scheduled"),
        ("on_the_way","On The Way"),
        ("collected","Collected"),
        ("completed","Completed")
    )

    request = models.OneToOneField(
        Request,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES
    )

    pickup_time = models.DateTimeField()