from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Result
from .forms import HallTicketForm
from attendance.models import AttendanceRecord
from student.models import StudentProfile


def result_list(request):
    """Landing page for results lookup - requires hall ticket entry."""
    if request.method == 'POST':
        form = HallTicketForm(request.POST)
        if form.is_valid():
            hall_ticket = form.cleaned_data['hall_ticket']
            try:
                student = StudentProfile.objects.get(hall_ticket=hall_ticket)
                # redirect to results detail page with encrypted or session-based lookup
                request.session['verified_hall_ticket'] = hall_ticket
                return redirect('results:student_results', student_id=student.id)
            except StudentProfile.DoesNotExist:
                messages.error(request, 'Invalid hall ticket number.')
    else:
        form = HallTicketForm()
    
    return render(request, 'results/enter_hall_ticket.html', {'form': form})


def student_results(request, student_id):
    """Display results for verified student."""
    # Verify that session has matching hall_ticket
    verified_hall_ticket = request.session.get('verified_hall_ticket')
    
    try:
        student = StudentProfile.objects.get(id=student_id)
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('results:result_list')
    
    # Verify the hall_ticket matches the student being viewed
    if not verified_hall_ticket or student.hall_ticket != verified_hall_ticket:
        messages.error(request, 'Unauthorized access. Please enter your hall ticket.')
        return redirect('results:result_list')
    
    results = Result.objects.filter(student=student).select_related('course').order_by('-updated_at')
    attendance = AttendanceRecord.objects.filter(student=student).select_related('course').order_by('-date')[:5]
    
    return render(request, 'results/student_results.html', {
        'student': student,
        'results': results,
        'attendance': attendance,
    })
