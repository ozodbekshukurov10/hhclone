from django.db import models
from django.conf import settings


class Resume(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='resume')
    photo = models.ImageField(upload_to='resume_photos/', blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    desired_position = models.CharField(max_length=255)
    desired_position_uz = models.CharField(max_length=255, blank=True, null=True)
    desired_position_ru = models.CharField(max_length=255, blank=True, null=True)
    desired_position_en = models.CharField(max_length=255, blank=True, null=True)
    salary = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    currency = models.CharField(max_length=10, default='UZS')
    category = models.ForeignKey('vacancies.Category', on_delete=models.SET_NULL, null=True, blank=True)
    location = models.CharField(max_length=255, blank=True)
    about = models.TextField(blank=True)
    about_uz = models.TextField(blank=True, null=True)
    about_ru = models.TextField(blank=True, null=True)
    about_en = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    views_count = models.IntegerField(default=0)
    file = models.FileField(upload_to='resume_files/', blank=True, null=True, help_text="PDF formatda")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Rezume'
        verbose_name_plural = 'Rezumelar'

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.desired_position}"


class Experience(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='experiences')
    company_name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Tajriba'
        verbose_name_plural = 'Tajribalar'
        ordering = ('-start_date',)


class Education(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='educations')
    institution = models.CharField(max_length=255)
    degree = models.CharField(max_length=255)
    field_of_study = models.CharField(max_length=255, blank=True)
    start_year = models.IntegerField()
    end_year = models.IntegerField(null=True, blank=True)

    class Meta:
        verbose_name = "Ta'lim"
        verbose_name_plural = "Ta'limlar"


class Skill(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=255)
    level = models.CharField(max_length=50, blank=True, help_text="Boshlang'ich, O'rta, Yuqori")

    class Meta:
        verbose_name = 'Ko\'nikma'
        verbose_name_plural = 'Ko\'nikmalar'
