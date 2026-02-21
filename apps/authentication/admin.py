from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Company, User, UserProfile


@admin.register(User)
class ERPUserAdmin(UserAdmin):
	list_display = ('username', 'email', 'is_staff', 'is_active', 'is_mfa_enabled')
	list_filter = ('is_staff', 'is_active', 'is_mfa_enabled')
	search_fields = ('username', 'email', 'first_name', 'last_name')


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
	list_display = ('code', 'name', 'email', 'phone', 'created_at')
	search_fields = ('code', 'name', 'email')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
	list_display = ('user', 'company', 'role')
	list_filter = ('role', 'company')
	search_fields = ('user__username', 'company__name', 'company__code')

# Register your models here.
