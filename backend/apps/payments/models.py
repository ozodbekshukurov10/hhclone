from django.db import models
from django.conf import settings


class PaymentPackage(models.Model):
    name = models.CharField(max_length=255)
    name_uz = models.CharField(max_length=255, blank=True, null=True)
    name_ru = models.CharField(max_length=255, blank=True, null=True)
    name_en = models.CharField(max_length=255, blank=True, null=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    duration_days = models.IntegerField(default=30)
    is_top = models.BooleanField(default=False, help_text="Vakansiyani TOP qilish")
    is_highlight = models.BooleanField(default=False, help_text="Kompaniyani highlight qilish")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'To\'lov paketi'
        verbose_name_plural = 'To\'lov paketlari'

    def __str__(self):
        return f"{self.name} - {self.price} UZS"


class Payment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Kutilmoqda'
        PAID = 'paid', 'To\'landi'
        FAILED = 'failed', 'Bekor qilindi'
        REFUNDED = 'refunded', 'Qaytarildi'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payments')
    package = models.ForeignKey(PaymentPackage, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_system = models.CharField(max_length=50, choices=[
        ('payme', 'Payme'),
        ('click', 'Click'),
    ])
    transaction_id = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'To\'lov'
        verbose_name_plural = 'To\'lovlar'
        ordering = ('-created_at',)

    def __str__(self):
        return f"{self.user.phone} - {self.amount} UZS"
