from django.shortcuts import render

from .models import AttendanceRecord


def attendance_overview(request):
    records = AttendanceRecord.objects.select_related('student', 'course').order_by('-date')[:10]
    return render(request, 'attendance/attendance.html', {'records': records})
