from django.contrib import admin

from .models import Assignment

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'due_date', 'total_marks', 'published')
    list_filter = ('published', 'course')
    search_fields = ('title', 'description')
