from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.db.models import Count
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView

from apps.authentication.forms import CompanyProfileForm, CompanyRegistrationForm, UserAccountForm, UserProfileForm
from apps.authentication.models import Company, User, UserProfile
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class AuthModuleStatusView(APIView):
	"""Simple operational status endpoint for authentication module."""

	permission_classes = [IsAuthenticated]

	def get(self, request):
		return Response({'module': 'authentication', 'status': 'ok'})


class AuthenticationHomeView(TemplateView):
	"""Web entry page for authentication and role management module."""

	template_name = 'authentication/index.html'

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context.update(
			{
				'company_count': Company.objects.count(),
				'user_count': User.objects.count(),
				'active_user_count': User.objects.filter(is_active=True).count(),
				'mfa_user_count': User.objects.filter(is_mfa_enabled=True).count(),
				'group_count': Group.objects.count(),
				'recent_users': User.objects.order_by('-date_joined')[:10],
				'recent_companies': Company.objects.order_by('-created_at')[:5],
				'top_groups': Group.objects.annotate(user_total=Count('user')).order_by('-user_total', 'name')[:5],
			}
		)
		return context


class CompanyRegisterView(FormView):
	"""Register a company and create the initial owner account."""

	template_name = 'authentication/register_company.html'
	form_class = CompanyRegistrationForm
	success_url = reverse_lazy('dashboard')

	def form_valid(self, form):
		company = Company.objects.create(
			name=form.cleaned_data['company_name'],
			code=form.cleaned_data['company_code'],
			email=form.cleaned_data.get('company_email', ''),
			phone=form.cleaned_data.get('company_phone', ''),
			address=form.cleaned_data.get('company_address', ''),
			city=form.cleaned_data.get('company_city', ''),
			region=form.cleaned_data.get('company_region', ''),
			logo=form.cleaned_data.get('company_logo'),
		)

		user = form.save(commit=False)
		user.email = form.cleaned_data.get('email', '')
		user.save()

		UserProfile.objects.create(user=user, company=company, role=UserProfile.Role.OWNER)

		login(self.request, user)
		messages.success(self.request, 'Company and owner account registered successfully.')
		return super().form_valid(form)


class ProfileSettingsView(FormView):
	"""Update authenticated user's company and avatar profile settings."""

	template_name = 'authentication/profile_settings.html'
	form_class = UserProfileForm
	success_url = reverse_lazy('auth-profile-settings')

	def dispatch(self, request, *args, **kwargs):
		if not request.user.is_authenticated:
			return redirect('/accounts/login/')
		return super().dispatch(request, *args, **kwargs)

	def get_profile(self):
		profile, _ = UserProfile.objects.get_or_create(user=self.request.user)
		return profile

	def get_form(self, form_class=None):
		form = super().get_form(form_class)
		form.instance = self.get_profile()
		return form

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		profile = self.get_profile()
		company = profile.company
		open_section = self.request.GET.get('open', '')
		if open_section not in {'account', 'avatar', 'company'}:
			open_section = ''
		context['open_section'] = open_section

		if self.request.method == 'POST':
			context['account_form'] = UserAccountForm(self.request.POST, instance=self.request.user)
			context['company_form'] = CompanyProfileForm(self.request.POST, self.request.FILES, instance=company)
		else:
			context['account_form'] = UserAccountForm(instance=self.request.user)
			context['company_form'] = CompanyProfileForm(instance=company)

		return context

	def post(self, request, *args, **kwargs):
		profile = self.get_profile()
		section = request.POST.get('section', '')
		account_form = UserAccountForm(request.POST, instance=request.user)
		profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
		company_form = CompanyProfileForm(request.POST, request.FILES, instance=profile.company)

		if section == 'account':
			if account_form.is_valid():
				account_form.save()
				messages.success(request, 'Account information updated successfully.')
				return redirect(self.success_url)
		elif section == 'avatar':
			if profile_form.is_valid():
				profile_form.save()
				messages.success(request, 'Avatar updated successfully.')
				return redirect(self.success_url)
		elif section == 'company':
			if company_form.is_valid():
				company = company_form.save()
				profile.company = company
				profile.save(update_fields=['company'])
				messages.success(request, 'Company profile updated successfully.')
				return redirect(self.success_url)

		context = self.get_context_data(form=profile_form)
		context['account_form'] = account_form
		context['company_form'] = company_form
		return self.render_to_response(context)
