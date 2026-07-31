from django.apps import AppConfig


class StudentConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'student'

    def ready(self):
        from django.contrib.auth.models import User
        from django.db.models.signals import post_save
        from .models import StudentProfile

        def create_student_profile(sender, instance, created, **kwargs):
            if created:
                StudentProfile.objects.get_or_create(user=instance)

        post_save.connect(create_student_profile, sender=User)
