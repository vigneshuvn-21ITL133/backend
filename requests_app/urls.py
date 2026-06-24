from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    FoodRequestViewSet,
    IncomingRequestView,
)

router = DefaultRouter()

router.register(
    r"",
    FoodRequestViewSet,
    basename="food-request"
)

urlpatterns = [
    path("", include(router.urls)),

    path(
        "incoming/",
        IncomingRequestView.as_view(),
        name="incoming-requests"
    ),
]