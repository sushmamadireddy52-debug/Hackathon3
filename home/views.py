from django.shortcuts import render

from assignments.models import Assignment
from attendance.models import AttendanceRecord
from courses.models import Course
from quiz.models import Quiz
from student.models import StudentProfile


def index(request):
    courses = Course.objects.filter(active=True).order_by('-created_at')[:6]
    context = {
        'courses': courses,
        'course_count': Course.objects.filter(active=True).count(),
        'assignment_count': Assignment.objects.count(),
        'quiz_count': Quiz.objects.filter(active=True).count(),
        'attendance_count': AttendanceRecord.objects.count(),
        'student_profile': None,
        'student_attendance_count': 0,
    }

    if request.user.is_authenticated:
        student_profile = StudentProfile.objects.filter(user=request.user).first()
        if student_profile:
            context['student_profile'] = student_profile
            context['student_attendance_count'] = AttendanceRecord.objects.filter(student=student_profile).count()
            context['starter_score'] = min(max(student_profile.points or 10, 10), 100)

    return render(request, 'home/index.html', context)
