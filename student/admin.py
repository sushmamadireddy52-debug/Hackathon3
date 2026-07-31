from django.contrib import admin

from .models import StudentProfile

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'streak_days', 'completed_assignments', 'completed_quizzes', 'points')
    search_fields = ('user__username', 'user__email')
