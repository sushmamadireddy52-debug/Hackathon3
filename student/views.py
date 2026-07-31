from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from assignments.models import Assignment
from attendance.models import AttendanceRecord
from courses.models import Course
from quiz.models import Quiz
from results.models import Result
from .models import StudentProfile


@login_required
def dashboard(request):
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    enrolled_courses = profile.enrolled_courses.all()
    if not enrolled_courses.exists():
        enrolled_courses = Course.objects.filter(active=True)[:4]

    assignments = Assignment.objects.filter(course__in=enrolled_courses).order_by('due_date')[:5]
    quizzes = Quiz.objects.filter(course__in=enrolled_courses, active=True)[:5]
    results = Result.objects.filter(student=profile).order_by('-updated_at')[:5]
    attendance = AttendanceRecord.objects.filter(student=profile).order_by('-date')[:5]

    return render(request, 'student/dashboard.html', {
        'profile': profile,
        'enrolled_courses': enrolled_courses,
        'assignments': assignments,
        'quizzes': quizzes,
        'results': results,
        'attendance': attendance,
    })
