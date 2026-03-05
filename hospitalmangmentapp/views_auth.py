from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse

# The original custom_login logic was an older, separate login page
# that included demo credentials and a registration link.  We now use
# the unified `user_login` view defined in views.py for both public and
# admin access.  To avoid duplicate templates we simply delegate here.

from .views import user_login as unified_login


def custom_login(request):
    """Redirect to the shared authentication page.

    The URL configuration still points at this view under the `auth`
    namespace so changing it to call the common handler prevents any
    broken links and removes the need for the old template.
    """
    return unified_login(request)

def custom_logout(request):
    """Custom logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('auth:login')

def create_superuser_if_not_exists():
    """Helper function to create superuser if it doesn't exist"""
    from django.contrib.auth.models import User
    
    if not User.objects.filter(username='prudence').exists():
        User.objects.create_superuser(
            username='prudence',
            email='prudence@hospital.com',
            password='karugi',
            first_name='Prudence',
            last_name='Karugi'
        )

def create_admin_user_if_not_exists():
    """Helper function to create admin user if it doesn't exist"""
    from django.contrib.auth.models import User
    
    if not User.objects.filter(username='admin').exists():
        User.objects.create_user(
            username='admin',
            email='admin@hospital.com',
            password='root',
            first_name='Hospital',
            last_name='Administrator',
            is_staff=True
        )
