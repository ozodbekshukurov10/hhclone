from rest_framework import serializers
from .models import Company


class CompanySerializer(serializers.ModelSerializer):
    vacancy_count = serializers.IntegerField(read_only=True)
    application_count = serializers.IntegerField(read_only=True)
    max_salary = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = Company
        fields = '__all__'
