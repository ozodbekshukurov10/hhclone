from rest_framework import serializers
from .models import Category, Vacancy


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class VacancyListSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.name', read_only=True)
    company_logo = serializers.ImageField(source='company.logo', read_only=True)
    company_size = serializers.CharField(source='company.size', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Vacancy
        fields = ('id', 'title', 'company', 'company_name', 'company_logo', 'company_size', 'category', 'category_name',
                  'salary_from', 'salary_to', 'currency', 'employment_type', 'experience_level',
                  'location', 'is_active', 'is_top', 'views_count', 'created_at')


class VacancyDetailSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.name', read_only=True)
    company_logo = serializers.ImageField(source='company.logo', read_only=True)
    company_size = serializers.CharField(source='company.size', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Vacancy
        fields = '__all__'
