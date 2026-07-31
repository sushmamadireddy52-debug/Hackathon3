from django.db import models
from django.utils import timezone


class Assignment(models.Model):
    course = models.ForeignKey('courses.Course', on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=220)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    total_marks = models.PositiveIntegerField(default=100)
    published = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.title} ({self.course.title})'


class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey('student.StudentProfile', on_delete=models.CASCADE, related_name='submissions')
    content = models.TextField(blank=True)
    uploaded_file = models.FileField(upload_to='submissions/%Y/%m/%d/', blank=True, null=True)
    submitted_at = models.DateTimeField(default=timezone.now)
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    feedback = models.TextField(blank=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f'Submission by {self.student} for {self.assignment.title}'

