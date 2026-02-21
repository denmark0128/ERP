from django.urls import path

from .views import ClientCreateView, ClientDeleteView, ClientListView, ClientsHomeView, ClientUpdateView

urlpatterns = [
    path('', ClientsHomeView.as_view(), name='clients-home'),
    path('records/', ClientListView.as_view(), name='clients-list'),
    path('records/create/', ClientCreateView.as_view(), name='clients-create'),
    path('records/<int:pk>/edit/', ClientUpdateView.as_view(), name='clients-edit'),
    path('records/<int:pk>/delete/', ClientDeleteView.as_view(), name='clients-delete'),
]
