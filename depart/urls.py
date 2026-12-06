from django.urls import path
from . import views

app_name = 'depart'

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_department, name='add_department'),
    path('departments/', views.department_list, name='department_list'),
    path('department/', views.department_detail, name='department_detail'),
    path('about/', views.about, name='about'),
  
]

