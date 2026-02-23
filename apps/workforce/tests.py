from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from .forms import AttendanceForm
from .models import Attendance, Department, Employee, EmployeeSchedule, Payroll
from .services import PayrollComputationService


class WorkforceModuleTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='workforce-user',
            email='workforce-user@example.com',
            password='password123',
        )
        self.department = Department.objects.create(code='HR', name='Human Resources')
        self.employee = Employee.objects.create(
            employee_code='EMP-001',
            full_name='John Workforce',
            hire_date=date(2026, 1, 1),
            department=self.department,
            base_salary=Decimal('22000.00'),
        )

    def test_workforce_status_endpoint_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.get('/api/v1/workforce/status/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'module': 'workforce', 'status': 'ok'})

    def test_attendance_form_computes_late_and_undertime_minutes(self):
        form = AttendanceForm(
            data={
                'employee': self.employee.id,
                'attendance_date': '2026-02-01',
                'status': Attendance.STATUS_PRESENT,
                'scheduled_start': '08:00',
                'scheduled_end': '17:00',
                'clock_in': '08:30',
                'clock_out': '16:45',
                'notes': 'Traffic',
            }
        )
        self.assertTrue(form.is_valid(), form.errors)
        attendance = form.save()

        self.assertEqual(attendance.late_minutes, 30)
        self.assertEqual(attendance.undertime_minutes, 15)

    def test_payroll_computation_uses_attendance_deductions(self):
        Attendance.objects.create(
            employee=self.employee,
            attendance_date=date(2026, 2, 1),
            status=Attendance.STATUS_PRESENT,
            scheduled_start='08:00',
            scheduled_end='17:00',
            clock_in='08:30',
            clock_out='16:45',
            late_minutes=30,
            undertime_minutes=15,
        )
        Attendance.objects.create(
            employee=self.employee,
            attendance_date=date(2026, 2, 2),
            status=Attendance.STATUS_ABSENT,
        )

        result = PayrollComputationService.calculate(
            employee=self.employee,
            period_start=date(2026, 2, 1),
            period_end=date(2026, 2, 28),
            additions=Decimal('1000.00'),
            other_deductions=Decimal('50.00'),
        )

        payroll = Payroll.objects.create(
            payroll_number='PR-0001',
            employee=self.employee,
            period_start=date(2026, 2, 1),
            period_end=date(2026, 2, 28),
            gross_pay=result['gross_pay'],
            absent_days=result['absent_days'],
            late_minutes=result['late_minutes'],
            undertime_minutes=result['undertime_minutes'],
            late_deduction=result['late_deduction'],
            undertime_deduction=result['undertime_deduction'],
            absent_deduction=result['absent_deduction'],
            additions=Decimal('1000.00'),
            other_deductions=Decimal('50.00'),
        )

        self.assertEqual(result['absent_days'], 1)
        self.assertEqual(result['late_minutes'], 30)
        self.assertEqual(result['undertime_minutes'], 15)
        self.assertEqual(payroll.deductions, result['deductions'])
        self.assertEqual(payroll.net_pay, result['net_pay'])

    def test_employee_tenure_display_for_today_hire_date(self):
        employee = Employee.objects.create(
            employee_code='EMP-NEW',
            full_name='New Hire',
            hire_date=date.today(),
            department=self.department,
            base_salary=Decimal('10000.00'),
        )

        self.assertEqual(employee.tenure_display, '0y 0m 0d')

    def test_schedule_requires_time_when_not_day_off(self):
        schedule = EmployeeSchedule(employee=self.employee, weekday=EmployeeSchedule.Weekday.MONDAY, is_day_off=False)
        with self.assertRaises(ValidationError):
            schedule.full_clean()

    def test_attendance_form_uses_employee_schedule_for_day(self):
        EmployeeSchedule.objects.create(
            employee=self.employee,
            weekday=EmployeeSchedule.Weekday.SATURDAY,
            scheduled_start='09:00',
            scheduled_end='18:00',
            is_day_off=False,
        )

        form = AttendanceForm(
            data={
                'employee': self.employee.id,
                'attendance_date': '2026-02-21',
                'status': Attendance.STATUS_PRESENT,
                'scheduled_start': '08:00',
                'scheduled_end': '17:00',
                'clock_in': '09:15',
                'clock_out': '17:30',
                'notes': 'Saturday shift',
            }
        )

        self.assertTrue(form.is_valid(), form.errors)
        attendance = form.save()
        self.assertEqual(str(attendance.scheduled_start), '09:00:00')
        self.assertEqual(str(attendance.scheduled_end), '18:00:00')
        self.assertEqual(attendance.late_minutes, 15)
        self.assertEqual(attendance.undertime_minutes, 30)
