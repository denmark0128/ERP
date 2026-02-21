from django import forms

from .models import Department, Employee, Payroll


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['code', 'name', 'location', 'is_active']


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['employee_code', 'full_name', 'email', 'phone', 'hire_date', 'department', 'base_salary', 'is_active']
        widgets = {
            'hire_date': forms.DateInput(attrs={'type': 'date'}),
        }


class PayrollForm(forms.ModelForm):
    class Meta:
        model = Payroll
        fields = ['payroll_number', 'employee', 'period_start', 'period_end', 'gross_pay', 'deductions']
        widgets = {
            'period_start': forms.DateInput(attrs={'type': 'date'}),
            'period_end': forms.DateInput(attrs={'type': 'date'}),
        }
