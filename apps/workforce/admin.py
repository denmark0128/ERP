from django.contrib import admin

from .models import Department, Employee, Payroll


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'location', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('code', 'name', 'location')


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employee_code', 'full_name', 'department', 'hire_date', 'base_salary', 'is_active')
    list_filter = ('department', 'is_active')
    search_fields = ('employee_code', 'full_name', 'email')


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ('payroll_number', 'employee', 'period_start', 'period_end', 'gross_pay', 'deductions', 'net_pay')
    list_filter = ('period_start', 'period_end')
    search_fields = ('payroll_number', 'employee__employee_code', 'employee__full_name')
