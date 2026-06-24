from rest_framework import serializers
from .models import Donation, DonationImage


class DonationImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonationImage
        fields = ["id", "image"]


class DonationSerializer(serializers.ModelSerializer):

    donor_name = serializers.CharField(
        source="donor.username",
        read_only=True
    )

    images = DonationImageSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Donation

        fields = [
            "id",
            "title",
            "description",
            "food_type",
            "quantity",
            "address",
            "expiry_time",
            "available",
            "created_at",
            "donor_name",
            "images",
        ]