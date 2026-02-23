"""Workforce module services for attendance and payroll computations."""

from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP

from .models import Attendance

WORK_DAYS_PER_MONTH = Decimal('22')
HOURS_PER_DAY = Decimal('8')
MINUTES_PER_HOUR = Decimal('60')


class PayrollComputationService:
    """Compute payroll deduction breakdown from attendance records."""

    @staticmethod
    def _minutes_between(start_time, end_time) -> int:
        start_dt = datetime.combine(datetime.today(), start_time)
        end_dt = datetime.combine(datetime.today(), end_time)
        return int((end_dt - start_dt).total_seconds() // 60)

    @classmethod
    def calculate(cls, *, employee, period_start, period_end, additions=Decimal('0'), other_deductions=Decimal('0')) -> dict:
        attendance_qs = Attendance.objects.filter(
            employee=employee,
            attendance_date__gte=period_start,
            attendance_date__lte=period_end,
        )

        absent_days = attendance_qs.filter(status=Attendance.STATUS_ABSENT).count()
        late_minutes = int(sum(attendance_qs.values_list('late_minutes', flat=True)))
        undertime_minutes = int(sum(attendance_qs.values_list('undertime_minutes', flat=True)))

        minute_rate = (
            employee.base_salary
            / WORK_DAYS_PER_MONTH
            / HOURS_PER_DAY
            / MINUTES_PER_HOUR
        )
        daily_rate = employee.base_salary / WORK_DAYS_PER_MONTH

        late_deduction = (Decimal(late_minutes) * minute_rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        undertime_deduction = (Decimal(undertime_minutes) * minute_rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        absent_deduction = (Decimal(absent_days) * daily_rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        gross_pay = employee.base_salary
        deductions = late_deduction + undertime_deduction + absent_deduction + Decimal(other_deductions)
        net_pay = gross_pay + Decimal(additions) - deductions

        return {
            'absent_days': absent_days,
            'late_minutes': late_minutes,
            'undertime_minutes': undertime_minutes,
            'late_deduction': late_deduction,
            'undertime_deduction': undertime_deduction,
            'absent_deduction': absent_deduction,
            'gross_pay': gross_pay,
            'deductions': deductions,
            'net_pay': net_pay,
        }
