from django.db import models
from django.conf import settings


class SavedVacancy(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='saved_vacancies')
    vacancy = models.ForeignKey('vacancies.Vacancy', on_delete=models.CASCADE, related_name='saved_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Saqlangan vakansiya'
        verbose_name_plural = 'Saqlangan vakansiyalar'
        unique_together = ('user', 'vacancy')
        ordering = ('-created_at',)

    def __str__(self):
        return f"{self.user.phone} -> {self.vacancy.title}"
