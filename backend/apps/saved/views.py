from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import SavedVacancy
from .serializers import SavedVacancySerializer


class SavedVacancyViewSet(viewsets.ModelViewSet):
    serializer_class = SavedVacancySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SavedVacancy.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
