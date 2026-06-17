from rest_framework import serializers

from .models import *


class DonationImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonationImage
        fields = "__all__"


class DonationSerializer(serializers.ModelSerializer):

    images = DonationImageSerializer(
        many=True,
        read_only=True
    )

    donor_name = serializers.CharField(
        source='donor.username',
        read_only=True
    )

    class Meta:
        model = Donation

        fields = [
            'id',
            'title',
            'description',
            'food_type',
            'quantity',
            'address',
            'expiry_time',
            'available',
            'created_at',
            'donor',
            'donor_name',
            'images'
        ]

        read_only_fields = [
            'donor',
            'created_at'
        ]