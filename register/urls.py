from django.urls import path
from . import views

app_name = 'register'

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_student, name='register'),
    path('students/', views.student_list, name='student_list'),
    path('student/', views.student_detail, name='student_detail'),
    path('about/', views.about, name='about'),
]