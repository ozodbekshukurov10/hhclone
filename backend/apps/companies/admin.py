from django.contrib import admin
from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'industry', 'location', 'verified', 'created_at')
    list_filter = ('verified', 'industry')
    search_fields = ('name',)
