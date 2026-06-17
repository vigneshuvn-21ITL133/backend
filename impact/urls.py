from rest_framework.routers import DefaultRouter
from .views import ImpactViewSet

router = DefaultRouter()
router.register('', ImpactViewSet)

urlpatterns = router.urls