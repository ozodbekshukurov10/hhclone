from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, VacancyViewSet

router = DefaultRouter()
router.register('categories', CategoryViewSet)
router.register('', VacancyViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
