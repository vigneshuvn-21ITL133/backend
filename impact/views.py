from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import *
from .serializers import ImpactSerializer


class ImpactViewSet(viewsets.ModelViewSet):

    queryset = Impact.objects.all()

    serializer_class = ImpactSerializer