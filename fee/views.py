from django.shortcuts import render

def home(request):
    return render(request, 'fee/home.html')

def add_payment(request):
    return render(request, 'fee/add_payment.html')

def payment_list(request):
    return render(request, 'fee/payment_list.html')

def payment_detail(request):
    return render(request, 'fee/payment_detail.html')

def about(request):
    return render(request, 'fee/about.html')