from django.db import models
from django.conf import settings


class Application(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Ko\'rilmagan'
        VIEWED = 'viewed', 'Ko\'rilgan'
        ACCEPTED = 'accepted', 'Qabul qilingan'
        REJECTED = 'rejected', 'Rad etilgan'

    vacancy = models.ForeignKey('vacancies.Vacancy', on_delete=models.CASCADE, related_name='applications')
    resume = models.ForeignKey('resumes.Resume', on_delete=models.CASCADE, related_name='applications')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Ariza'
        verbose_name_plural = 'Arizalar'
        unique_together = ('vacancy', 'user')
        ordering = ('-created_at',)

    def __str__(self):
        return f"{self.user.get_full_name()} -> {self.vacancy.title}"
