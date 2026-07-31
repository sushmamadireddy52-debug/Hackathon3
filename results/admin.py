from django.contrib import admin

from .models import Result

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'score', 'grade', 'updated_at')
    list_filter = ('grade', 'course')
    search_fields = ('student__user__username', 'course__title')
