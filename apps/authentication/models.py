import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class Company(models.Model):
	"""Tenant-like company profile for ERP ownership and branding."""

	name = models.CharField(max_length=255)
	code = models.CharField(max_length=30, unique=True)
	email = models.EmailField(blank=True)
	phone = models.CharField(max_length=30, blank=True)
	address = models.CharField(max_length=255, blank=True)
	city = models.CharField(max_length=100, blank=True)
	region = models.CharField(max_length=100, blank=True)
	logo = models.ImageField(upload_to='company_logos/', null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['name']

	def __str__(self) -> str:
		return f'{self.code} - {self.name}'


class User(AbstractUser):
	"""Custom user model with UUID primary key for enterprise identity consistency."""

	id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
	email = models.EmailField(unique=True)
	is_mfa_enabled = models.BooleanField(default=False)

	class Meta:
		ordering = ['username']

	def __str__(self) -> str:
		return self.username


class UserProfile(models.Model):
	"""Application profile metadata for ERP users."""

	class Role(models.TextChoices):
		OWNER = 'OWNER', 'Owner'
		MANAGER = 'MANAGER', 'Manager'
		EMPLOYEE = 'EMPLOYEE', 'Employee'

	user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
	company = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True, blank=True, related_name='users')
	avatar = models.ImageField(upload_to='user_avatars/', null=True, blank=True)
	role = models.CharField(max_length=20, choices=Role.choices, default=Role.EMPLOYEE)

	class Meta:
		ordering = ['user__username']

	def __str__(self) -> str:
		return f'{self.user.username} ({self.role})'

# Create your models here.
