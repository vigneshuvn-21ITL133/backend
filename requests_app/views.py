from rest_framework import viewsets

from .models import *
from .serializers import FoodRequestSerializer


class FoodRequestViewSet(viewsets.ModelViewSet):

    queryset = FoodRequest.objects.all()

    serializer_class = FoodRequestSerializer