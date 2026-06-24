from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListAPIView

from .models import FoodRequest
from .serializers import FoodRequestSerializer


class FoodRequestViewSet(viewsets.ModelViewSet):

    serializer_class = FoodRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FoodRequest.objects.filter(
            requester=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(
            requester=self.request.user
        )


class IncomingRequestView(ListAPIView):

    serializer_class = FoodRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FoodRequest.objects.filter(
            donation__donor=self.request.user
        )