from rest_framework import viewsets, filters, permissions
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Vacancy
from .serializers import CategorySerializer, VacancyListSerializer, VacancyDetailSerializer


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class VacancyViewSet(viewsets.ModelViewSet):
    queryset = Vacancy.objects.filter(is_active=True)
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ('category', 'employment_type', 'experience_level', 'location', 'company')
    search_fields = ('title', 'description', 'company__name', 'location', 'tags')
    ordering_fields = ('created_at', 'salary_from', 'views_count')
    ordering = ('-is_top', '-created_at')

    def get_serializer_class(self):
        if self.action == 'list':
            return VacancyListSerializer
        return VacancyDetailSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
