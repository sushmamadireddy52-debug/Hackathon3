from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Assignment, Submission
from .forms import SubmissionForm


def assignment_list(request):
    assignments = Assignment.objects.select_related('course').order_by('due_date')[:10]
    return render(request, 'assignments/assignments.html', {'assignments': assignments})


def assignment_detail(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    submissions = None
    if request.user.is_authenticated:
        # try to find the student's profile and submission
        try:
            student_profile = request.user.student_profile
        except Exception:
            student_profile = None
        if student_profile:
            submissions = Submission.objects.filter(assignment=assignment, student=student_profile)

    return render(request, 'assignments/assignment_detail.html', {'assignment': assignment, 'submissions': submissions})


@login_required
def submit_assignment(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    try:
        student_profile = request.user.student_profile
    except Exception:
        student_profile = None
    if not student_profile:
        return redirect('assignments:assignment_list')

    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.assignment = assignment
            submission.student = student_profile
            submission.save()
            return redirect('assignments:assignment_detail', pk=assignment.pk)
    else:
        form = SubmissionForm()

    return render(request, 'assignments/submit_assignment.html', {'assignment': assignment, 'form': form})
