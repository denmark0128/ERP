from django.db import models


class Client(models.Model):
	"""Represents a business customer account in the ERP."""

	code = models.CharField(max_length=30, unique=True)
	name = models.CharField(max_length=255)
	email = models.EmailField(blank=True)
	phone = models.CharField(max_length=30, blank=True)
	credit_limit = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	is_active = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['name']

	def __str__(self) -> str:
		return f'{self.code} - {self.name}'


class ClientContact(models.Model):
	"""Primary and secondary client contacts for communication workflows."""

	client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='contacts')
	full_name = models.CharField(max_length=255)
	email = models.EmailField(blank=True)
	phone = models.CharField(max_length=30, blank=True)
	is_primary = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-is_primary', 'full_name']

	def __str__(self) -> str:
		return f'{self.client.code}: {self.full_name}'

# Create your models here.
