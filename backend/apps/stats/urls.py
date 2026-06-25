from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ViewStatViewSet

router = DefaultRouter()
router.register('', ViewStatViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
