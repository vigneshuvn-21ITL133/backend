from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import *
from .serializers import PickupSerializer


class PickupViewSet(viewsets.ModelViewSet):

    queryset = Pickup.objects.all()

    serializer_class = PickupSerializer