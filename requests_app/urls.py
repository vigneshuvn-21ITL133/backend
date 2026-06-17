from rest_framework.routers import DefaultRouter
from .views import FoodRequestViewSet

router = DefaultRouter()
router.register('', FoodRequestViewSet)

urlpatterns = router.urls