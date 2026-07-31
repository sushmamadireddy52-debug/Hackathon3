from django.urls import path

from . import views

app_name = 'results'

urlpatterns = [
    path('', views.result_list, name='result_list'),
    path('student/<int:student_id>/', views.student_results, name='student_results'),
]
