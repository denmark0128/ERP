from django.shortcuts import redirect


class AuthenticationRequiredMiddleware:
    """Require authentication for all web app pages except allowed public routes."""

    def __init__(self, get_response):
        self.get_response = get_response
        self.public_prefixes = (
            '/accounts/login/',
            '/accounts/logout/',
            '/authentication/register-company/',
            '/admin/',
            '/static/',
            '/media/',
            '/api/',
        )

    def __call__(self, request):
        if request.user.is_authenticated:
            return self.get_response(request)

        path = request.path
        if any(path.startswith(prefix) for prefix in self.public_prefixes):
            return self.get_response(request)

        return redirect(f"/accounts/login/?next={path}")
