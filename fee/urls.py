from django.urls import path
from . import views

app_name = 'fee'

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_payment, name='add_payment'),
    path('payments/', views.payment_list, name='payment_list'),
    path('payment/', views.payment_detail, name='payment_detail'),
    path('about/', views.about, name='about'),
]