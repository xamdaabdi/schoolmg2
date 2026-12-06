from django.shortcuts import render

def home(request):
    return render(request, 'register/home.html')

def register_student(request):
    return render(request, 'register/register.html')

def student_list(request):
    return render(request, 'register/student_list.html')

def student_detail(request):
    return render(request, 'register/student_detail.html')

def about(request):
    return render(request, 'register/about.html')