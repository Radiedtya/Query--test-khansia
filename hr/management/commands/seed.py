# from django.core.management.base import BaseCommand
# from hr.models import *

# class Command(BaseCommand):
#     def handle(self, *args, **kwargs):

#         # Department
#         it = Department.objects.create(name="IT")
#         hr = Department.objects.create(name="HR")

#         # Job
#         staff = Job.objects.create(title="Staff")
#         manager = Job.objects.create(title="Manager")

#         # Employee
#         e1 = Employee.objects.create(name="Andi", job=staff, department=it, salary=3000000)
#         e2 = Employee.objects.create(name="Budi", job=manager, department=it, salary=15000000)

#         # Job History
#         JobHistory.objects.create(employee=e1, job=staff, start_date="2021-01-01", end_date="2022-01-01")
#         JobHistory.objects.create(employee=e1, job=manager, start_date="2022-02-01", end_date="2024-01-01")

#         self.stdout.write(self.style.SUCCESS('Data dummy berhasil dibuat!'))

from django.core.management.base import BaseCommand
from hr.models import *
from datetime import date

class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        # 🔹 Department
        it = Department.objects.create(name="IT")
        hr = Department.objects.create(name="HR")
        finance = Department.objects.create(name="Finance")
        marketing = Department.objects.create(name="Marketing")
        ops = Department.objects.create(name="Operations")

        # 🔹 Job
        staff = Job.objects.create(title="Staff")
        supervisor = Job.objects.create(title="Supervisor")
        manager = Job.objects.create(title="Manager")
        director = Job.objects.create(title="Director")
        analyst = Job.objects.create(title="Analyst")

        # 🔹 Employee
        e1 = Employee.objects.create(name="Andi", job=staff, department=it, salary=3000000)
        e2 = Employee.objects.create(name="Budi", job=manager, department=it, salary=15000000)
        e3 = Employee.objects.create(name="Citra", job=supervisor, department=hr, salary=7000000)
        e4 = Employee.objects.create(name="Dedi", job=director, department=finance, salary=20000000)
        e5 = Employee.objects.create(name="Eka", job=analyst, department=marketing, salary=8000000)
        e6 = Employee.objects.create(name="Fajar", job=staff, department=ops, salary=4000000)
        e7 = Employee.objects.create(name="Gina", job=manager, department=hr, salary=12000000)

        # 🔹 Job History
        JobHistory.objects.create(employee=e1, job=staff, start_date=date(2021,1,1), end_date=date(2022,1,1))
        JobHistory.objects.create(employee=e1, job=supervisor, start_date=date(2022,2,1), end_date=date(2024,1,1))

        JobHistory.objects.create(employee=e2, job=manager, start_date=date(2020,1,1), end_date=date(2024,1,1))

        JobHistory.objects.create(employee=e3, job=staff, start_date=date(2019,1,1), end_date=date(2021,1,1))
        JobHistory.objects.create(employee=e3, job=supervisor, start_date=date(2021,2,1), end_date=date(2024,1,1))

        JobHistory.objects.create(employee=e4, job=manager, start_date=date(2018,1,1), end_date=date(2020,1,1))
        JobHistory.objects.create(employee=e4, job=director, start_date=date(2020,2,1), end_date=date(2024,1,1))

        JobHistory.objects.create(employee=e5, job=analyst, start_date=date(2022,1,1), end_date=date(2024,1,1))

        JobHistory.objects.create(employee=e6, job=staff, start_date=date(2023,1,1), end_date=date(2024,1,1))

        JobHistory.objects.create(employee=e7, job=supervisor, start_date=date(2020,1,1), end_date=date(2022,1,1))
        JobHistory.objects.create(employee=e7, job=manager, start_date=date(2022,2,1), end_date=date(2024,1,1))

        self.stdout.write(self.style.SUCCESS('🔥 Data dummy banyak & variatif berhasil dibuat!'))