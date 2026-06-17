from django.db import models
from accounts.models import User


class Impact(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    meals_shared = models.IntegerField(default=0)

    people_helped = models.IntegerField(default=0)

    co2_saved = models.FloatField(default=0)

    total_donations = models.IntegerField(default=0)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username