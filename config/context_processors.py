from apps.authentication.models import UserProfile


def sidebar_profile_context(request):
    """Provide safe sidebar profile and company context for all templates."""

    profile = None
    company = None
    if request.user.is_authenticated:
        profile = UserProfile.objects.select_related('company').filter(user=request.user).first()
        if profile:
            company = profile.company

    return {
        'sidebar_profile': profile,
        'sidebar_company': company,
    }
