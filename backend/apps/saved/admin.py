from django.contrib import admin
from .models import SavedVacancy


@admin.register(SavedVacancy)
class SavedVacancyAdmin(admin.ModelAdmin):
    list_display = ('user', 'vacancy', 'created_at')
