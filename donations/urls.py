from rest_framework.routers import DefaultRouter

from .views import (
    DonationViewSet,
    DonationImageViewSet
)

router = DefaultRouter()

router.register(
    'donations',
    DonationViewSet,
    basename='donations'
)

router.register(
    'donation-images',
    DonationImageViewSet,
    basename='donation-images'
)

urlpatterns = router.urls