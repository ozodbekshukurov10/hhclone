from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ResumeViewSet, ExperienceViewSet, EducationViewSet, SkillViewSet

router = DefaultRouter()
router.register('', ResumeViewSet, basename='resume')
router.register('experiences', ExperienceViewSet, basename='experience')
router.register('educations', EducationViewSet, basename='education')
router.register('skills', SkillViewSet, basename='skill')

urlpatterns = [
    path('', include(router.urls)),
]
