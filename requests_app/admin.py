from django.contrib import admin
from .models import FoodRequest


@admin.register(FoodRequest)
class FoodRequestAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "requester",
        "donation",
        "quantity_requested",
        "status",
        "pickup_date",
    )

    list_filter = (
        "status",
        "pickup_date",
    )

    search_fields = (
        "requester__username",
        "donation__title",
    )