from django.contrib.auth.models import User
from django.db import models


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    hall_ticket = models.CharField(max_length=50, unique=True, blank=True, null=True)
    enrolled_courses = models.ManyToManyField('courses.Course', blank=True, related_name='students')
    streak_days = models.PositiveIntegerField(default=0)
    completed_assignments = models.PositiveIntegerField(default=0)
    completed_quizzes = models.PositiveIntegerField(default=0)
    points = models.PositiveIntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.hall_ticket:
            prefix = 'EDU'
            base = f"{prefix}-{self.user.username.upper()}"
            self.hall_ticket = base[:50]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.user.get_full_name() or self.user.username
