from django.contrib import admin

from .models import Course, CourseTopic


class CourseTopicInline(admin.TabularInline):
    model = CourseTopic
    extra = 1
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'level', 'duration_hours', 'active', 'created_at')
    list_filter = ('level', 'active')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CourseTopicInline]
