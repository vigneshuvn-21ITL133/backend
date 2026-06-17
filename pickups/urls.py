from rest_framework.routers import DefaultRouter
from .views import PickupViewSet

router = DefaultRouter()
router.register('', PickupViewSet)

urlpatterns = router.urls