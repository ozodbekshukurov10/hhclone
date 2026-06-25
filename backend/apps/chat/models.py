from django.db import models
from django.conf import settings


class Conversation(models.Model):
    class Type(models.TextChoices):
        PRIVATE = 'private', 'Shaxsiy'
        PUBLIC = 'public', 'Ommaviy'
        SELF = 'self', 'O\'zimga eslatma'

    participants = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='conversations')
    vacancy = models.ForeignKey('vacancies.Vacancy', on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=255, blank=True)
    type = models.CharField(max_length=20, choices=Type.choices, default=Type.PRIVATE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Suhbat'
        verbose_name_plural = 'Suhbatlar'
        ordering = ('-updated_at',)

    def __str__(self):
        return self.title or f"Suhbat #{self.id}"


class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField(blank=True)
    file = models.FileField(upload_to='chat_files/', blank=True, null=True)
    image = models.ImageField(upload_to='chat_images/', blank=True, null=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Xabar'
        verbose_name_plural = 'Xabarlar'
        ordering = ('created_at',)

    def __str__(self):
        return f"{self.sender.phone}: {self.text[:50]}"
