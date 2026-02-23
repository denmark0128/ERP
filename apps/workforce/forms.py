from django import forms
from datetime import datetime

from .models import Attendance, Department, Employee, EmployeeSchedule, Payroll


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['code', 'name', 'location', 'is_active']


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            'employee_code',
            'full_name',
            'job_title',
            'email',
            'phone',
            'manager',
            'hire_date',
            'employment_status',
            'emergency_contact_name',
            'emergency_contact_phone',
            'department',
            'base_salary',
            'is_active',
        ]
        widgets = {
            'hire_date': forms.DateInput(attrs={'type': 'date'}),
        }


class EmployeeScheduleForm(forms.ModelForm):
    class Meta:
        model = EmployeeSchedule
        fields = ['employee', 'weekday', 'scheduled_start', 'scheduled_end', 'is_day_off']
        widgets = {
            'scheduled_start': forms.TimeInput(attrs={'type': 'time'}),
            'scheduled_end': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        is_day_off = cleaned_data.get('is_day_off')
        scheduled_start = cleaned_data.get('scheduled_start')
        scheduled_end = cleaned_data.get('scheduled_end')

        if is_day_off:
            cleaned_data['scheduled_start'] = None
            cleaned_data['scheduled_end'] = None
            return cleaned_data

        if not scheduled_start or not scheduled_end:
            raise forms.ValidationError('Scheduled start and end are required when the day is not marked as day off.')

        start_dt = datetime.combine(datetime.today(), scheduled_start)
        end_dt = datetime.combine(datetime.today(), scheduled_end)
        if end_dt <= start_dt:
            self.add_error('scheduled_end', 'Scheduled end must be later than scheduled start.')

        return cleaned_data


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = [
            'employee',
            'attendance_date',
            'status',
            'scheduled_start',
            'scheduled_end',
            'clock_in',
            'clock_out',
            'notes',
        ]
        widgets = {
            'attendance_date': forms.DateInput(attrs={'type': 'date'}),
            'scheduled_start': forms.TimeInput(attrs={'type': 'time'}),
            'scheduled_end': forms.TimeInput(attrs={'type': 'time'}),
            'clock_in': forms.TimeInput(attrs={'type': 'time'}),
            'clock_out': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        employee = cleaned_data.get('employee')
        attendance_date = cleaned_data.get('attendance_date')
        status = cleaned_data.get('status')
        scheduled_start = cleaned_data.get('scheduled_start')
        scheduled_end = cleaned_data.get('scheduled_end')
        clock_in = cleaned_data.get('clock_in')
        clock_out = cleaned_data.get('clock_out')

        if employee and attendance_date:
            schedule = employee.get_schedule_for_date(attendance_date)
            if schedule:
                if schedule.is_day_off:
                    cleaned_data['status'] = Attendance.STATUS_LEAVE
                    cleaned_data['scheduled_start'] = None
                    cleaned_data['scheduled_end'] = None
                    cleaned_data['late_minutes'] = 0
                    cleaned_data['undertime_minutes'] = 0
                    return cleaned_data

                cleaned_data['scheduled_start'] = schedule.scheduled_start
                cleaned_data['scheduled_end'] = schedule.scheduled_end
                scheduled_start = schedule.scheduled_start
                scheduled_end = schedule.scheduled_end

        if not scheduled_start or not scheduled_end:
            cleaned_data['late_minutes'] = 0
            cleaned_data['undertime_minutes'] = 0
            return cleaned_data

        start_dt = datetime.combine(datetime.today(), scheduled_start)
        end_dt = datetime.combine(datetime.today(), scheduled_end)
        if end_dt <= start_dt:
            self.add_error('scheduled_end', 'Scheduled end must be later than scheduled start.')
            return cleaned_data

        if status == Attendance.STATUS_PRESENT:
            late_minutes = 0
            undertime_minutes = 0
            if clock_in:
                clock_in_dt = datetime.combine(datetime.today(), clock_in)
                if clock_in_dt > start_dt:
                    late_minutes = int((clock_in_dt - start_dt).total_seconds() // 60)

            if clock_out:
                clock_out_dt = datetime.combine(datetime.today(), clock_out)
                if clock_out_dt < end_dt:
                    undertime_minutes = int((end_dt - clock_out_dt).total_seconds() // 60)

            cleaned_data['late_minutes'] = max(late_minutes, 0)
            cleaned_data['undertime_minutes'] = max(undertime_minutes, 0)
        else:
            cleaned_data['late_minutes'] = 0
            cleaned_data['undertime_minutes'] = 0

        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.late_minutes = self.cleaned_data.get('late_minutes', 0)
        instance.undertime_minutes = self.cleaned_data.get('undertime_minutes', 0)
        if commit:
            instance.save()
        return instance


class PayrollForm(forms.ModelForm):
    class Meta:
        model = Payroll
        fields = ['payroll_number', 'employee', 'period_start', 'period_end', 'additions', 'other_deductions']
        widgets = {
            'period_start': forms.DateInput(attrs={'type': 'date'}),
            'period_end': forms.DateInput(attrs={'type': 'date'}),
        }
