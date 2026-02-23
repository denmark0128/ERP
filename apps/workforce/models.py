from datetime import date, timedelta

from django.core.exceptions import ValidationError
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

    class EmploymentStatus(models.TextChoices):
        ACTIVE = 'ACTIVE', 'Active'
        PROBATION = 'PROBATION', 'Probation'
        RESIGNED = 'RESIGNED', 'Resigned'
        TERMINATED = 'TERMINATED', 'Terminated'

    employee_code = models.CharField(max_length=30, unique=True)
    full_name = models.CharField(max_length=255)
    job_title = models.CharField(max_length=120, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    manager = models.ForeignKey('self', on_delete=models.PROTECT, null=True, blank=True, related_name='team_members')
    hire_date = models.DateField()
    employment_status = models.CharField(max_length=20, choices=EmploymentStatus.choices, default=EmploymentStatus.ACTIVE)
    emergency_contact_name = models.CharField(max_length=255, blank=True)
    emergency_contact_phone = models.CharField(max_length=30, blank=True)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='employees')
    base_salary = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['employee_code']

    @property
    def tenure_breakdown(self) -> dict:
        today = date.today()
        if self.hire_date > today:
            return {'years': 0, 'months': 0, 'days': 0}

        years = today.year - self.hire_date.year
        months = today.month - self.hire_date.month
        days = today.day - self.hire_date.day

        if days < 0:
            last_day_previous_month = today.replace(day=1) - timedelta(days=1)
            days += last_day_previous_month.day
            months -= 1

        if months < 0:
            months += 12
            years -= 1

        return {'years': max(years, 0), 'months': max(months, 0), 'days': max(days, 0)}

    @property
    def tenure_display(self) -> str:
        tenure = self.tenure_breakdown
        return f"{tenure['years']}y {tenure['months']}m {tenure['days']}d"

    def __str__(self) -> str:
        return f'{self.employee_code} - {self.full_name}'

    def get_schedule_for_date(self, work_date):
        return self.schedules.filter(weekday=work_date.weekday()).first()


class EmployeeSchedule(models.Model):
    """Per-employee weekly schedule settings for attendance and payroll computation."""

    class Weekday(models.IntegerChoices):
        MONDAY = 0, 'Monday'
        TUESDAY = 1, 'Tuesday'
        WEDNESDAY = 2, 'Wednesday'
        THURSDAY = 3, 'Thursday'
        FRIDAY = 4, 'Friday'
        SATURDAY = 5, 'Saturday'
        SUNDAY = 6, 'Sunday'

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='schedules')
    weekday = models.PositiveSmallIntegerField(choices=Weekday.choices)
    scheduled_start = models.TimeField(null=True, blank=True)
    scheduled_end = models.TimeField(null=True, blank=True)
    is_day_off = models.BooleanField(default=False)

    class Meta:
        ordering = ['employee__employee_code', 'weekday']
        constraints = [
            models.UniqueConstraint(fields=['employee', 'weekday'], name='workforce_employee_weekday_schedule_unique'),
        ]

    def clean(self):
        if self.is_day_off:
            return
        if not self.scheduled_start or not self.scheduled_end:
            raise ValidationError('Scheduled start and end are required when day off is not selected.')
        if self.scheduled_end <= self.scheduled_start:
            raise ValidationError('Scheduled end must be later than scheduled start.')

    def save(self, *args, **kwargs):
        if self.is_day_off:
            self.scheduled_start = None
            self.scheduled_end = None
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f'{self.employee.employee_code} - {self.get_weekday_display()}'


class Attendance(models.Model):
    """Daily attendance log with deduction-impact fields."""

    STATUS_PRESENT = 'present'
    STATUS_ABSENT = 'absent'
    STATUS_LEAVE = 'leave'
    STATUS_CHOICES = [
        (STATUS_PRESENT, 'Present'),
        (STATUS_ABSENT, 'Absent'),
        (STATUS_LEAVE, 'Leave'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.PROTECT, related_name='attendances')
    attendance_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PRESENT)
    scheduled_start = models.TimeField(default='08:00', null=True, blank=True)
    scheduled_end = models.TimeField(default='17:00', null=True, blank=True)
    clock_in = models.TimeField(null=True, blank=True)
    clock_out = models.TimeField(null=True, blank=True)
    late_minutes = models.PositiveIntegerField(default=0)
    undertime_minutes = models.PositiveIntegerField(default=0)
    notes = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-attendance_date', 'employee__employee_code']
        constraints = [
            models.UniqueConstraint(
                fields=['employee', 'attendance_date'],
                name='workforce_attendance_employee_date_unique',
            ),
        ]

    def save(self, *args, **kwargs):
        if self.status != self.STATUS_PRESENT:
            self.late_minutes = 0
            self.undertime_minutes = 0
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f'{self.employee.employee_code} - {self.attendance_date}'


class Payroll(models.Model):
    """Payroll record per employee and pay period."""

    payroll_number = models.CharField(max_length=40, unique=True)
    employee = models.ForeignKey(Employee, on_delete=models.PROTECT, related_name='payrolls')
    period_start = models.DateField()
    period_end = models.DateField()
    gross_pay = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    absent_days = models.PositiveIntegerField(default=0)
    late_minutes = models.PositiveIntegerField(default=0)
    undertime_minutes = models.PositiveIntegerField(default=0)
    late_deduction = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    undertime_deduction = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    absent_deduction = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    other_deductions = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    additions = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    processed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-processed_at']
        constraints = [
            models.CheckConstraint(condition=Q(gross_pay__gte=0), name='payroll_gross_non_negative'),
            models.CheckConstraint(condition=Q(late_deduction__gte=0), name='payroll_late_deduction_non_negative'),
            models.CheckConstraint(condition=Q(undertime_deduction__gte=0), name='payroll_undertime_deduction_non_negative'),
            models.CheckConstraint(condition=Q(absent_deduction__gte=0), name='payroll_absent_deduction_non_negative'),
            models.CheckConstraint(condition=Q(other_deductions__gte=0), name='payroll_other_deductions_non_negative'),
            models.CheckConstraint(condition=Q(additions__gte=0), name='payroll_additions_non_negative'),
            models.CheckConstraint(condition=Q(deductions__gte=0), name='payroll_deductions_non_negative'),
            models.CheckConstraint(condition=Q(net_pay__gte=0), name='payroll_net_non_negative'),
            models.CheckConstraint(condition=Q(period_end__gte=models.F('period_start')), name='payroll_period_valid'),
        ]

    def save(self, *args, **kwargs):
        self.deductions = (
            self.late_deduction
            + self.undertime_deduction
            + self.absent_deduction
            + self.other_deductions
        )
        self.net_pay = self.gross_pay + self.additions - self.deductions
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.payroll_number
