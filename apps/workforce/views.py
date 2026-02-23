from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .forms import AttendanceForm, DepartmentForm, EmployeeForm, EmployeeScheduleForm, PayrollForm
from .models import Attendance, Department, Employee, EmployeeSchedule, Payroll
from .services import PayrollComputationService


class WorkforceModuleStatusView(APIView):
    """Simple operational status endpoint for workforce module."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'module': 'workforce', 'status': 'ok'})


class WorkforceHomeView(TemplateView):
    """Web entry page for workforce and payroll module."""

    template_name = 'workforce/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'department_count': Department.objects.count(),
                'employee_count': Employee.objects.count(),
                'schedule_count': EmployeeSchedule.objects.count(),
                'attendance_count': Attendance.objects.count(),
                'payroll_count': Payroll.objects.count(),
                'recent_employees': Employee.objects.select_related('department').order_by('-created_at')[:10],
                'recent_schedules': EmployeeSchedule.objects.select_related('employee').order_by('-id')[:10],
                'recent_attendances': Attendance.objects.select_related('employee').order_by('-attendance_date', '-created_at')[:10],
                'recent_payrolls': Payroll.objects.select_related('employee').order_by('-processed_at')[:10],
            }
        )
        return context


class DepartmentListView(ListView):
    template_name = 'workforce/department_list.html'
    model = Department
    context_object_name = 'departments'
    paginate_by = 20


class DepartmentCreateView(CreateView):
    template_name = 'workforce/department_form.html'
    model = Department
    form_class = DepartmentForm
    success_url = reverse_lazy('departments-list')


class DepartmentUpdateView(UpdateView):
    template_name = 'workforce/department_form.html'
    model = Department
    form_class = DepartmentForm
    success_url = reverse_lazy('departments-list')


class DepartmentDeleteView(DeleteView):
    template_name = 'workforce/department_confirm_delete.html'
    model = Department
    success_url = reverse_lazy('departments-list')


class EmployeeListView(ListView):
    template_name = 'workforce/employee_list.html'
    model = Employee
    context_object_name = 'employees'
    paginate_by = 20


class EmployeeCreateView(CreateView):
    template_name = 'workforce/employee_form.html'
    model = Employee
    form_class = EmployeeForm
    success_url = reverse_lazy('employees-list')


class EmployeeUpdateView(UpdateView):
    template_name = 'workforce/employee_form.html'
    model = Employee
    form_class = EmployeeForm
    success_url = reverse_lazy('employees-list')


class EmployeeDeleteView(DeleteView):
    template_name = 'workforce/employee_confirm_delete.html'
    model = Employee
    success_url = reverse_lazy('employees-list')


class EmployeeScheduleListView(ListView):
    template_name = 'workforce/schedule_list.html'
    model = EmployeeSchedule
    context_object_name = 'schedules'
    paginate_by = 50


class EmployeeScheduleCreateView(CreateView):
    template_name = 'workforce/schedule_form.html'
    model = EmployeeSchedule
    form_class = EmployeeScheduleForm
    success_url = reverse_lazy('schedules-list')


class EmployeeScheduleUpdateView(UpdateView):
    template_name = 'workforce/schedule_form.html'
    model = EmployeeSchedule
    form_class = EmployeeScheduleForm
    success_url = reverse_lazy('schedules-list')


class EmployeeScheduleDeleteView(DeleteView):
    template_name = 'workforce/schedule_confirm_delete.html'
    model = EmployeeSchedule
    success_url = reverse_lazy('schedules-list')


class AttendanceListView(ListView):
    template_name = 'workforce/attendance_list.html'
    model = Attendance
    context_object_name = 'attendances'
    paginate_by = 20


class AttendanceCreateView(CreateView):
    template_name = 'workforce/attendance_form.html'
    model = Attendance
    form_class = AttendanceForm
    success_url = reverse_lazy('attendance-list')


class AttendanceUpdateView(UpdateView):
    template_name = 'workforce/attendance_form.html'
    model = Attendance
    form_class = AttendanceForm
    success_url = reverse_lazy('attendance-list')


class AttendanceDeleteView(DeleteView):
    template_name = 'workforce/attendance_confirm_delete.html'
    model = Attendance
    success_url = reverse_lazy('attendance-list')


class PayrollListView(ListView):
    template_name = 'workforce/payroll_list.html'
    model = Payroll
    context_object_name = 'payrolls'
    paginate_by = 20


class PayrollCreateView(CreateView):
    template_name = 'workforce/payroll_form.html'
    model = Payroll
    form_class = PayrollForm
    success_url = reverse_lazy('payrolls-list')

    def form_valid(self, form):
        payroll = form.save(commit=False)
        computation = PayrollComputationService.calculate(
            employee=payroll.employee,
            period_start=payroll.period_start,
            period_end=payroll.period_end,
            additions=payroll.additions,
            other_deductions=payroll.other_deductions,
        )
        payroll.gross_pay = computation['gross_pay']
        payroll.absent_days = computation['absent_days']
        payroll.late_minutes = computation['late_minutes']
        payroll.undertime_minutes = computation['undertime_minutes']
        payroll.late_deduction = computation['late_deduction']
        payroll.undertime_deduction = computation['undertime_deduction']
        payroll.absent_deduction = computation['absent_deduction']
        payroll.deductions = computation['deductions']
        payroll.net_pay = computation['net_pay']
        payroll.save()
        self.object = payroll
        return HttpResponseRedirect(self.get_success_url())


class PayrollUpdateView(UpdateView):
    template_name = 'workforce/payroll_form.html'
    model = Payroll
    form_class = PayrollForm
    success_url = reverse_lazy('payrolls-list')

    def form_valid(self, form):
        payroll = form.save(commit=False)
        computation = PayrollComputationService.calculate(
            employee=payroll.employee,
            period_start=payroll.period_start,
            period_end=payroll.period_end,
            additions=payroll.additions,
            other_deductions=payroll.other_deductions,
        )
        payroll.gross_pay = computation['gross_pay']
        payroll.absent_days = computation['absent_days']
        payroll.late_minutes = computation['late_minutes']
        payroll.undertime_minutes = computation['undertime_minutes']
        payroll.late_deduction = computation['late_deduction']
        payroll.undertime_deduction = computation['undertime_deduction']
        payroll.absent_deduction = computation['absent_deduction']
        payroll.deductions = computation['deductions']
        payroll.net_pay = computation['net_pay']
        payroll.save()
        self.object = payroll
        return HttpResponseRedirect(self.get_success_url())


class PayrollDeleteView(DeleteView):
    template_name = 'workforce/payroll_confirm_delete.html'
    model = Payroll
    success_url = reverse_lazy('payrolls-list')
