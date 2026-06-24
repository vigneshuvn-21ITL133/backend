from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import FoodRequest
from .serializers import FoodRequestSerializer


class FoodRequestViewSet(viewsets.ModelViewSet):

    serializer_class = FoodRequestSerializer
    permission_classes = [IsAuthenticated]

    queryset = FoodRequest.objects.all()

    def get_queryset(self):

        return FoodRequest.objects.filter(
            requester=self.request.user
        ).order_by("-created_at")

    def perform_create(self, serializer):

        serializer.save(
            requester=self.request.user
        )