from django.contrib import admin

from .models import TeacherProfile

@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'expertise', 'joined_at')
    search_fields = ('user__username', 'expertise')
