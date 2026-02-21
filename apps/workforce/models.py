from django.db import models
from django.db.models import Q


class Department(models.Model):
    """Operational department in the organization."""

    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=120)
    location = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['code']

    def __str__(self) -> str:
        return f'{self.code} - {self.name}'


class Employee(models.Model):
    """Employee master record tied to a department."""

    employee_code = models.CharField(max_length=30, unique=True)
    full_name = models.CharField(max_length=255)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    hire_date = models.DateField()
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='employees')
    base_salary = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['employee_code']

    def __str__(self) -> str:
        return f'{self.employee_code} - {self.full_name}'


class Payroll(models.Model):
    """Payroll record per employee and pay period."""

    payroll_number = models.CharField(max_length=40, unique=True)
    employee = models.ForeignKey(Employee, on_delete=models.PROTECT, related_name='payrolls')
    period_start = models.DateField()
    period_end = models.DateField()
    gross_pay = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    processed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-processed_at']
        constraints = [
            models.CheckConstraint(condition=Q(gross_pay__gte=0), name='payroll_gross_non_negative'),
            models.CheckConstraint(condition=Q(deductions__gte=0), name='payroll_deductions_non_negative'),
            models.CheckConstraint(condition=Q(net_pay__gte=0), name='payroll_net_non_negative'),
        ]

    def save(self, *args, **kwargs):
        self.net_pay = self.gross_pay - self.deductions
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.payroll_number
