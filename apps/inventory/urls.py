from django.urls import path

from .views import (
    CategoryCreateView,
    CategoryDeleteView,
    CategoryListView,
    CategoryUpdateView,
    InventoryHomeView,
    ProductCreateView,
    ProductDeleteView,
    ProductListView,
    ProductUpdateView,
)

urlpatterns = [
    path('', InventoryHomeView.as_view(), name='inventory-home'),
    path('categories/', CategoryListView.as_view(), name='categories-list'),
    path('categories/create/', CategoryCreateView.as_view(), name='categories-create'),
    path('categories/<int:pk>/edit/', CategoryUpdateView.as_view(), name='categories-edit'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='categories-delete'),
    path('products/', ProductListView.as_view(), name='products-list'),
    path('products/create/', ProductCreateView.as_view(), name='products-create'),
    path('products/<int:pk>/edit/', ProductUpdateView.as_view(), name='products-edit'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='products-delete'),
]
