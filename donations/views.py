from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser

from .models import Donation, DonationImage
from .serializers import DonationSerializer


class DonationViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated]   
    serializer_class = DonationSerializer
    parser_classes = (
        MultiPartParser,
        FormParser,
    )

    queryset = Donation.objects.all().order_by(
        "-created_at"
    )

    def perform_create(self, serializer):

        donation = serializer.save(
            donor=self.request.user
        )

        images = self.request.FILES.getlist(
            "images"
        )

        for image in images:
            DonationImage.objects.create(
                donation=donation,
                image=image
            )