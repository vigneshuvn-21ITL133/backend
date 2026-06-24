from django.contrib import admin
from .models import Donation, DonationImage


class DonationImageInline(admin.TabularInline):
    model = DonationImage
    extra = 1


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "food_type",
        "quantity",
        "donor",
        "available",
        "created_at",
    )

    list_filter = (
        "food_type",
        "available",
    )

    search_fields = (
        "title",
        "donor__username",
    )

    inlines = [DonationImageInline]


admin.site.register(DonationImage)