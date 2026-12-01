from django.shortcuts import render
from django.conf import settings


def context(extra=None):
    value = {'API_BASE_URL': settings.API_BASE_URL}
    if extra:
        value.update(extra)
    return value

def dashboard(request): return render(request, 'dashboard.html', context())
def departments(request): return render(request, 'departments.html', context())
def department_form(request, pk=None): return render(request, 'department_form.html', context({'department_id': pk}))
def students(request): return render(request, 'students.html', context())
def student_form(request, pk=None): return render(request, 'student_form.html', context({'student_id': pk}))
