from rest_framework import serializers
from .models import ViewStat


class ViewStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = ViewStat
        fields = '__all__'
