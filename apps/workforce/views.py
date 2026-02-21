from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .forms import DepartmentForm, EmployeeForm, PayrollForm
from .models import Department, Employee, Payroll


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
                'payroll_count': Payroll.objects.count(),
                'recent_employees': Employee.objects.select_related('department').order_by('-created_at')[:10],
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


class PayrollUpdateView(UpdateView):
    template_name = 'workforce/payroll_form.html'
    model = Payroll
    form_class = PayrollForm
    success_url = reverse_lazy('payrolls-list')


class PayrollDeleteView(DeleteView):
    template_name = 'workforce/payroll_confirm_delete.html'
    model = Payroll
    success_url = reverse_lazy('payrolls-list')
