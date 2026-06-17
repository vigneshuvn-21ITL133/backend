from rest_framework import serializers
from .models import *


class ImpactSerializer(serializers.ModelSerializer):

    class Meta:
        model = Impact
        fields = "__all__"