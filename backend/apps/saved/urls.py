from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SavedVacancyViewSet

router = DefaultRouter()
router.register('', SavedVacancyViewSet, basename='saved')

urlpatterns = [
    path('', include(router.urls)),
]
