from rest_framework import serializers
from .models import FoodRequest


class FoodRequestSerializer(serializers.ModelSerializer):

    donation_title = serializers.CharField(
        source="donation.title",
        read_only=True
    )

    donor_name = serializers.CharField(
        source="donation.donor.username",
        read_only=True
    )

    class Meta:
        model = FoodRequest

        fields = [
            "id",
            "donation",
            "donation_title",
            "donor_name",
            "quantity_requested",
            "pickup_date",
            "pickup_time",
            "note",
            "status",
            "created_at",
        ]

        read_only_fields = [
            "status",
            "created_at",
        ]