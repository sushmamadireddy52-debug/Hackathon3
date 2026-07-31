from django.shortcuts import render

from .models import Quiz


def quiz_list(request):
    quizzes = Quiz.objects.select_related('course').filter(active=True).order_by('-created_at')[:10]
    return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes})
