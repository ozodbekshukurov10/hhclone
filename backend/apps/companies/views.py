from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Max
from .models import Company
from .serializers import CompanySerializer


class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.annotate(
        vacancy_count=Count('vacancies', distinct=True),
        application_count=Count('vacancies__applications', distinct=True),
        max_salary=Max('vacancies__salary_to'),
    )
    serializer_class = CompanySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ('name', 'industry', 'location')
    ordering_fields = ('created_at', 'vacancy_count', 'application_count', 'max_salary')
    ordering = ('-created_at',)
