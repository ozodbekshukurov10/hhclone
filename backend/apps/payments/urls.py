from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PaymentPackageViewSet, PaymentViewSet

router = DefaultRouter()
router.register('packages', PaymentPackageViewSet)
router.register('', PaymentViewSet, basename='payment')

urlpatterns = [
    path('', include(router.urls)),
]
