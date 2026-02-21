from django.urls import path

from .views import (
    DepartmentCreateView,
    DepartmentDeleteView,
    DepartmentListView,
    DepartmentUpdateView,
    EmployeeCreateView,
    EmployeeDeleteView,
    EmployeeListView,
    EmployeeUpdateView,
    PayrollCreateView,
    PayrollDeleteView,
    PayrollListView,
    PayrollUpdateView,
    WorkforceHomeView,
)

urlpatterns = [
    path('', WorkforceHomeView.as_view(), name='workforce-home'),
    path('departments/', DepartmentListView.as_view(), name='departments-list'),
    path('departments/create/', DepartmentCreateView.as_view(), name='departments-create'),
    path('departments/<int:pk>/edit/', DepartmentUpdateView.as_view(), name='departments-edit'),
    path('departments/<int:pk>/delete/', DepartmentDeleteView.as_view(), name='departments-delete'),
    path('employees/', EmployeeListView.as_view(), name='employees-list'),
    path('employees/create/', EmployeeCreateView.as_view(), name='employees-create'),
    path('employees/<int:pk>/edit/', EmployeeUpdateView.as_view(), name='employees-edit'),
    path('employees/<int:pk>/delete/', EmployeeDeleteView.as_view(), name='employees-delete'),
    path('payrolls/', PayrollListView.as_view(), name='payrolls-list'),
    path('payrolls/create/', PayrollCreateView.as_view(), name='payrolls-create'),
    path('payrolls/<int:pk>/edit/', PayrollUpdateView.as_view(), name='payrolls-edit'),
    path('payrolls/<int:pk>/delete/', PayrollDeleteView.as_view(), name='payrolls-delete'),
]
