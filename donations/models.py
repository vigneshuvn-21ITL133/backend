from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Donation(models.Model):

    FOOD_TYPES = (
        ('cooked', 'Cooked Food'),
        ('fruits', 'Fruits & Vegetables'),
        ('bakery', 'Bakery'),
        ('packaged', 'Packaged Food'),
        ('beverage', 'Beverages'),
    )

    donor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='donations'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    food_type = models.CharField(
        max_length=50,
        choices=FOOD_TYPES
    )

    quantity = models.PositiveIntegerField()

    address = models.TextField()

    expiry_time = models.DateTimeField()

    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class DonationImage(models.Model):

    donation = models.ForeignKey(
        Donation,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='donations/'
    )

    def __str__(self):
        return f"{self.donation.title} Image"