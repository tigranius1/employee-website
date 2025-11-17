from django.shortcuts import render, redirect
from .models import Employee
from .forms import EmployeeForm


def employee_list(request):
    employees = Employee.objects.all()

    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'staff/employee_list.html', {
        'employees': employees,
        'form': form
    })
def schedule_page(request):
    return render(request, 'staff/schedule.html')


def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')  # После сохранения переходим к списку
    else:
        form = EmployeeForm()

    return render(request, 'staff/add_employee.html', {'form': form})
