# from django.shortcuts import render
# from .models import *
# from django.db.models import Min, Max

# def history(request):
#     data = []
#     if request.method == 'POST':
#         emp_id = request.POST.get('emp_id')

#         data = JobHistory.objects.filter(employee_id=emp_id)

#     return render(request, 'hr/history.html', {'data': data})

# def salary_range(request):
#     result = None

#     if request.method == 'POST':
#         dept_id = request.POST.get('dept_id')

#         dept = Department.objects.get(id=dept_id)

#         agg = Employee.objects.filter(department_id=dept_id)\
#             .aggregate(min_salary=Min('salary'), max_salary=Max('salary'))

#         result = {
#             'dept': dept.name,
#             'min': agg['min_salary'],
#             'max': agg['max_salary']
#         }

#     return render(request, 'hr/salary_range.html', {'result': result})

# def extreme_salary(request):
#     data = []

#     if request.method == 'POST':
#         dept_id = request.POST.get('dept_id')

#         employees = Employee.objects.filter(department_id=dept_id)

#         min_salary = employees.order_by('salary').first().salary
#         max_salary = employees.order_by('-salary').first().salary

#         data = employees.filter(salary__in=[min_salary, max_salary])

#     return render(request, 'hr/extreme_salary.html', {'data': data})


from django.shortcuts import render
from django.db.models import Min, Max
from .models import *

def dashboard(request):
    context = {}

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'history':
            emp_id = request.POST.get('emp_id')
            context['history'] = JobHistory.objects.filter(employee_id=emp_id)

        elif action == 'range':
            dept_id = request.POST.get('dept_id')
            dept = Department.objects.get(id=dept_id)

            agg = Employee.objects.filter(department_id=dept_id)\
                .aggregate(min_salary=Min('salary'), max_salary=Max('salary'))

            context['range'] = {
                'dept': dept.name,
                'min': agg['min_salary'],
                'max': agg['max_salary']
            }

        elif action == 'extreme':
            dept_id = request.POST.get('dept_id')
            employees = Employee.objects.filter(department_id=dept_id)

            min_salary = employees.order_by('salary').first().salary
            max_salary = employees.order_by('-salary').first().salary

            context['extreme'] = employees.filter(salary__in=[min_salary, max_salary])

    return render(request, 'hr/dashboard.html', context)