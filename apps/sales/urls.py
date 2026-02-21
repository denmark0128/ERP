from django.urls import path

from .views import SalesHomeView, SalesOrderCreateView, SalesOrderDeleteView, SalesOrderListView, SalesOrderUpdateView

urlpatterns = [
    path('', SalesHomeView.as_view(), name='sales-home'),
    path('orders/', SalesOrderListView.as_view(), name='sales-orders-list'),
    path('orders/create/', SalesOrderCreateView.as_view(), name='sales-orders-create'),
    path('orders/<int:pk>/edit/', SalesOrderUpdateView.as_view(), name='sales-orders-edit'),
    path('orders/<int:pk>/delete/', SalesOrderDeleteView.as_view(), name='sales-orders-delete'),
]
