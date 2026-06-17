from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import *

from .serializers import (
    DonationSerializer,
    DonationImageSerializer
)


class DonationViewSet(viewsets.ModelViewSet):

    queryset = Donation.objects.all().order_by('-created_at')

    serializer_class = DonationSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]

    def perform_create(self, serializer):

        serializer.save(
            donor=self.request.user
        )


class DonationImageViewSet(viewsets.ModelViewSet):

    queryset = DonationImage.objects.all()

    serializer_class = DonationImageSerializer