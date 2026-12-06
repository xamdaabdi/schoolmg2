from django.shortcuts import render

def home(request):
    return render(request, 'depart/home.html')

def add_department(request):
    return render(request, 'depart/add_department.html')

def department_list(request):
    return render(request, 'depart/department_list.html')

def department_detail(request):
    return render(request, 'depart/department_detail.html')

def about(request):
    return render(request, 'depart/about.html')