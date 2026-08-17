from django.contrib import admin
from .models import SurveyResponse


@admin.register(SurveyResponse)
class SurveyResponseAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'rating', 'age', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('full_name', 'email', 'comments')
    readonly_fields = ('created_at',)

