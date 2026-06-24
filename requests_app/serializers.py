from rest_framework import serializers
from .models import FoodRequest


class FoodRequestSerializer(serializers.ModelSerializer):

    donation_title = serializers.ReadOnlyField(
        source="donation.title"
    )

    donor_name = serializers.ReadOnlyField(
        source="donation.donor.username"
    )

    requester_name = serializers.ReadOnlyField(
        source="requester.username"
    )

    class Meta:
        model = FoodRequest

        fields = [
            "id",
            "donation",
            "donation_title",
            "donor_name",
            "requester",
            "requester_name",
            "quantity_requested",
            "pickup_date",
            "pickup_time",
            "notes",
            "status",
            "created_at",
        ]

        read_only_fields = [
            "requester",
            "status",
            "created_at",
        ]