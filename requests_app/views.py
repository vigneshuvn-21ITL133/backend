from rest_framework import viewsets
from .models import FoodRequest
from .serializers import FoodRequestSerializer


class FoodRequestViewSet(viewsets.ModelViewSet):

    queryset = FoodRequest.objects.all()

    serializer_class = FoodRequestSerializer