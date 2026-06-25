from rest_framework import viewsets, permissions
from .models import ViewStat
from .serializers import ViewStatSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from django.core.cache import cache
import json, urllib.request


class ViewStatViewSet(viewsets.ModelViewSet):
    queryset = ViewStat.objects.all()
    serializer_class = ViewStatSerializer
    permission_classes = [permissions.IsAdminUser]

    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        from apps.vacancies.models import Vacancy
        from apps.applications.models import Application
        from django.contrib.auth import get_user_model
        User = get_user_model()
        return Response({
            'total_users': User.objects.count(),
            'total_vacancies': Vacancy.objects.count(),
            'total_applications': Application.objects.count(),
            'active_vacancies': Vacancy.objects.filter(is_active=True).count(),
        })

    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def usd_rate(self, request):
        rate = cache.get('usd_to_uzs')
        if rate is None:
            try:
                req = urllib.request.Request(
                    'https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/',
                    headers={'User-Agent': 'Mozilla/5.0'}
                )
                data = json.loads(urllib.request.urlopen(req, timeout=5).read())
                if data:
                    rate = float(data[0]['Rate'])
            except Exception:
                rate = 12800.0
            cache.set('usd_to_uzs', rate, 60)
        return Response({'usd_to_uzs': rate, 'updated_at': None})
