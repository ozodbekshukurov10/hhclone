from django.contrib import admin
from .models import ViewStat


@admin.register(ViewStat)
class ViewStatAdmin(admin.ModelAdmin):
    list_display = ('vacancy', 'user', 'ip_address', 'created_at')
