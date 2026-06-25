from rest_framework import serializers
from .models import Application
from apps.vacancies.models import Vacancy


class VacancyMiniSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.name', read_only=True)
    company_logo = serializers.ImageField(source='company.logo', read_only=True)
    company_size = serializers.CharField(source='company.size', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Vacancy
        fields = ('id', 'title', 'company_name', 'company_logo', 'company_size', 'category_name',
                  'salary_from', 'salary_to', 'currency', 'location', 'employment_type', 'created_at')


class ApplicationSerializer(serializers.ModelSerializer):
    vacancy = VacancyMiniSerializer(read_only=True)
    vacancy_id = serializers.IntegerField(write_only=True)
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = Application
        fields = ('id', 'user', 'vacancy', 'vacancy_id', 'status', 'user_name', 'created_at')
        read_only_fields = ('user',)

    def create(self, validated_data):
        validated_data['vacancy'] = Vacancy.objects.get(id=validated_data.pop('vacancy_id'))
        return super().create(validated_data)
