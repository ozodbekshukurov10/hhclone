from django.contrib import admin
from .models import Category, Vacancy


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'category', 'employment_type', 'is_active', 'is_top', 'views_count', 'created_at')
    list_filter = ('is_active', 'is_top', 'employment_type', 'category')
    search_fields = ('title', 'description')
