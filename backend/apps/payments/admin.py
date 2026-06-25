from django.contrib import admin
from .models import PaymentPackage, Payment


@admin.register(PaymentPackage)
class PaymentPackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration_days', 'is_top', 'is_highlight', 'is_active')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'payment_system', 'status', 'created_at')
    list_filter = ('status', 'payment_system')
