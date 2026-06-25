from django.db import models
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=255)
    name_uz = models.CharField(max_length=255, blank=True, null=True)
    name_ru = models.CharField(max_length=255, blank=True, null=True)
    name_en = models.CharField(max_length=255, blank=True, null=True)
    icon = models.CharField(max_length=50, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Kategoriya'
        verbose_name_plural = 'Kategoriyalar'

    def __str__(self):
        return self.name


class Vacancy(models.Model):
    class EmploymentType(models.TextChoices):
        FULL_TIME = 'full_time', 'To\'liq stavka'
        PART_TIME = 'part_time', 'Yarim stavka'
        REMOTE = 'remote', 'Masofaviy'
        INTERNSHIP = 'internship', 'Stajirovka'
        PROJECT = 'project', 'Loyiha asosida'

    class ExperienceLevel(models.TextChoices):
        NO_EXPERIENCE = 'no_exp', 'Tajribasiz'
        LESS_1 = 'less_1', '1 yilgacha'
        FROM_1_TO_3 = '1_3', '1-3 yil'
        FROM_3_TO_5 = '3_5', '3-6 yil'
        MORE_THAN_5 = '5_plus', '5 yildan ortiq'

    title = models.CharField(max_length=255)
    title_uz = models.CharField(max_length=255, blank=True, null=True)
    title_ru = models.CharField(max_length=255, blank=True, null=True)
    title_en = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField()
    description_uz = models.TextField(blank=True, null=True)
    description_ru = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    requirements = models.TextField(blank=True)
    requirements_uz = models.TextField(blank=True, null=True)
    requirements_ru = models.TextField(blank=True, null=True)
    requirements_en = models.TextField(blank=True, null=True)
    salary_from = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    salary_to = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    currency = models.CharField(max_length=10, default='UZS')
    employment_type = models.CharField(max_length=20, choices=EmploymentType.choices, default=EmploymentType.FULL_TIME)
    experience_level = models.CharField(max_length=20, choices=ExperienceLevel.choices, default=ExperienceLevel.NO_EXPERIENCE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='vacancies')
    tags = models.CharField(max_length=500, blank=True, help_text="Vergul bilan ajrating")
    location = models.CharField(max_length=255, blank=True)
    company = models.ForeignKey('companies.Company', on_delete=models.CASCADE, related_name='vacancies')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    is_top = models.BooleanField(default=False)
    views_count = models.IntegerField(default=0)
    expired_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Vakansiya'
        verbose_name_plural = 'Vakansiyalar'
        ordering = ('-is_top', '-created_at')

    def __str__(self):
        return self.title
