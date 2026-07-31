from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from attendance.models import AttendanceRecord
from .models import TeacherProfile


@login_required
def teacher_dashboard(request):
    teacher_profile, _ = TeacherProfile.objects.get_or_create(user=request.user)
    courses = teacher_profile.courses.all()
    attendance_records = AttendanceRecord.objects.filter(course__in=courses).select_related('student', 'course').order_by('-date')[:5]
    attendance_count = AttendanceRecord.objects.filter(course__in=courses).count()
    return render(request, 'teacher/teacher_dashboard.html', {
        'teacher': teacher_profile,
        'courses': courses,
        'attendance_records': attendance_records,
        'attendance_count': attendance_count,
    })
