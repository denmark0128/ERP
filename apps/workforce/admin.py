from django.contrib import admin

from .models import Attendance, Department, Employee, EmployeeSchedule, Payroll


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'location', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('code', 'name', 'location')


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        'employee_code',
        'full_name',
        'job_title',
        'employment_status',
        'department',
        'manager',
        'hire_date',
        'base_salary',
        'is_active',
    )
    list_filter = ('department', 'employment_status', 'is_active')
    search_fields = ('employee_code', 'full_name', 'job_title', 'email', 'emergency_contact_name')


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = (
        'employee',
        'attendance_date',
        'status',
        'late_minutes',
        'undertime_minutes',
    )
    list_filter = ('status', 'attendance_date', 'employee__department')
    search_fields = ('employee__employee_code', 'employee__full_name', 'notes')


@admin.register(EmployeeSchedule)
class EmployeeScheduleAdmin(admin.ModelAdmin):
    list_display = ('employee', 'weekday', 'scheduled_start', 'scheduled_end', 'is_day_off')
    list_filter = ('weekday', 'is_day_off', 'employee__department')
    search_fields = ('employee__employee_code', 'employee__full_name')


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = (
        'payroll_number',
        'employee',
        'period_start',
        'period_end',
        'absent_days',
        'late_minutes',
        'undertime_minutes',
        'gross_pay',
        'deductions',
        'net_pay',
    )
    list_filter = ('period_start', 'period_end')
    search_fields = ('payroll_number', 'employee__employee_code', 'employee__full_name')
