from django.db import models
from django.conf import settings


class ViewStat(models.Model):
    vacancy = models.ForeignKey('vacancies.Vacancy', on_delete=models.CASCADE, related_name='view_stats')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    ip_address = models.CharField(max_length=45, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Ko\'rish statistikasi'
        verbose_name_plural = 'Ko\'rish statistikalari'
