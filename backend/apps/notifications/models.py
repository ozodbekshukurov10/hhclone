from django.db import models
from django.conf import settings


class Notification(models.Model):
    class Type(models.TextChoices):
        NEW_VACANCY = 'new_vacancy', 'Yangi vakansiya'
        APPLICATION_RECEIVED = 'application_received', 'Ariza keldi'
        APPLICATION_STATUS = 'application_status', 'Ariza holati o\'zgardi'
        MESSAGE = 'message', 'Yangi xabar'
        PAYMENT = 'payment', 'To\'lov holati'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(max_length=50, choices=Type.choices)
    title = models.CharField(max_length=255)
    title_uz = models.CharField(max_length=255, blank=True, null=True)
    title_ru = models.CharField(max_length=255, blank=True, null=True)
    title_en = models.CharField(max_length=255, blank=True, null=True)
    message = models.TextField()
    message_uz = models.TextField(blank=True, null=True)
    message_ru = models.TextField(blank=True, null=True)
    message_en = models.TextField(blank=True, null=True)
    link = models.CharField(max_length=500, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Bildirishnoma'
        verbose_name_plural = 'Bildirishnomalar'
        ordering = ('-created_at',)

    def __str__(self):
        return f"{self.user.phone} - {self.title}"
