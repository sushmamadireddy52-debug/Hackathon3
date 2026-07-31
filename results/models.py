from django.db import models


class Result(models.Model):
    student = models.ForeignKey('student.StudentProfile', on_delete=models.CASCADE, related_name='results')
    course = models.ForeignKey('courses.Course', on_delete=models.CASCADE, related_name='results')
    score = models.DecimalField(max_digits=5, decimal_places=2)
    grade = models.CharField(max_length=10)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f'{self.student.user.username} - {self.course.title} {self.score}'
