from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from .forms import CategoryForm, ProductForm
from apps.inventory.models import Category, Product, StockLedger, Warehouse
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class InventoryModuleStatusView(APIView):
	"""Simple operational status endpoint for inventory module."""

	permission_classes = [IsAuthenticated]

	def get(self, request):
		return Response({'module': 'inventory', 'status': 'ok'})


class InventoryHomeView(TemplateView):
	"""Web entry page for inventory module."""

	template_name = 'inventory/index.html'

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context.update(
			{
				'category_count': Category.objects.count(),
				'product_count': Product.objects.count(),
				'warehouse_count': Warehouse.objects.count(),
				'ledger_count': StockLedger.objects.count(),
				'recent_categories': Category.objects.order_by('code')[:10],
				'recent_products': Product.objects.order_by('-created_at')[:10],
				'recent_ledger': StockLedger.objects.select_related('product', 'warehouse').order_by('-created_at')[:10],
			}
		)
		return context


class CategoryListView(ListView):
	"""List view for product categories."""

	template_name = 'inventory/category_list.html'
	model = Category
	context_object_name = 'categories'
	paginate_by = 20


class CategoryCreateView(CreateView):
	"""Create view for category records."""

	template_name = 'inventory/category_form.html'
	model = Category
	form_class = CategoryForm
	success_url = reverse_lazy('categories-list')


class CategoryUpdateView(UpdateView):
	"""Update view for category records."""

	template_name = 'inventory/category_form.html'
	model = Category
	form_class = CategoryForm
	success_url = reverse_lazy('categories-list')


class CategoryDeleteView(DeleteView):
	"""Delete view for category records."""

	template_name = 'inventory/category_confirm_delete.html'
	model = Category
	success_url = reverse_lazy('categories-list')


class ProductListView(ListView):
	"""List view for products."""

	template_name = 'inventory/product_list.html'
	model = Product
	context_object_name = 'products'
	paginate_by = 20


class ProductCreateView(CreateView):
	"""Create view for product records."""

	template_name = 'inventory/product_form.html'
	model = Product
	form_class = ProductForm
	success_url = reverse_lazy('products-list')


class ProductUpdateView(UpdateView):
	"""Update view for product records."""

	template_name = 'inventory/product_form.html'
	model = Product
	form_class = ProductForm
	success_url = reverse_lazy('products-list')


class ProductDeleteView(DeleteView):
	"""Delete view for product records."""

	template_name = 'inventory/product_confirm_delete.html'
	model = Product
	success_url = reverse_lazy('products-list')

# Create your views here.
