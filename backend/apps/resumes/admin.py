from django.contrib import admin
from .models import Resume, Experience, Education, Skill


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('user', 'desired_position', 'category', 'is_active', 'created_at')
    list_filter = ('is_active', 'category')
    search_fields = ('user__phone', 'desired_position')


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('resume', 'company_name', 'position', 'start_date', 'end_date')


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('resume', 'institution', 'degree', 'start_year', 'end_year')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'level')
