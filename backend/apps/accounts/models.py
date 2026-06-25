import random
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    class Role(models.TextChoices):
        SEEKER = 'seeker', 'Ish qidiruvchi'
        EMPLOYER = 'employer', 'Ish beruvchi'
        ADMIN = 'admin', 'Admin'

    class Language(models.TextChoices):
        UZ = 'uz', "O'zbek"
        RU = 'ru', 'Русский'
        EN = 'en', 'English'

    phone = models.CharField(max_length=20, unique=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.SEEKER)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    language = models.CharField(max_length=5, choices=Language.choices, default=Language.UZ)
    phone_verified = models.BooleanField(default=False)
    email_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    company = models.ForeignKey(
        'companies.Company', on_delete=models.SET_NULL, null=True, blank=True, related_name='employees'
    )

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = 'Foydalanuvchi'
        verbose_name_plural = 'Foydalanuvchilar'

    def __str__(self):
        return self.get_full_name() or self.phone


class OTPCode(models.Model):
    phone = models.CharField(max_length=20, db_index=True)
    code = models.CharField(max_length=6)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=['phone', 'code'])]

    def __str__(self):
        return f"{self.phone}: {self.code}"

    @classmethod
    def generate(cls, phone):
        cls.objects.filter(phone=phone, is_verified=False).delete()
        code = str(random.randint(100000, 999999))
        return cls.objects.create(phone=phone, code=code)
