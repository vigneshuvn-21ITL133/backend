from rest_framework.routers import DefaultRouter
from .views import FoodRequestViewSet

router = DefaultRouter()

router.register(
    r"",
    FoodRequestViewSet,
    basename="requests"
)

urlpatterns = router.urls