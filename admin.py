from django.contrib import admin
from .models import TestResult

@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'mode', 'param', 'wpm', 'accuracy', 'created_at')
    list_filter = ('mode', 'created_at')
    search_fields = ('user__username',)