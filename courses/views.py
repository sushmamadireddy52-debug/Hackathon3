from django.shortcuts import get_object_or_404, render

from .models import Course, CourseTopic


def course_list(request):
    courses = Course.objects.filter(active=True).order_by('-created_at')
    return render(request, 'courses/course_list.html', {'courses': courses})


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    return render(request, 'courses/course_detail.html', {'course': course})


def topic_detail(request, course_slug, topic_slug):
    course = get_object_or_404(Course, slug=course_slug)
    topic = get_object_or_404(CourseTopic, course=course, slug=topic_slug)
    return render(request, 'courses/topic_detail.html', {'course': course, 'topic': topic})
