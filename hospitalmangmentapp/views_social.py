from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from allauth.socialaccount.providers.facebook.views import FacebookOAuth2Adapter
from allauth.socialaccount.providers.github.views import GitHubOAuth2Adapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.socialaccount.models import SocialAccount
from django.contrib.auth.models import User

class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    """Custom adapter to handle social authentication"""
    
    def pre_social_login(self, request, sociallogin):
        # You can customize the user data here
        if sociallogin.account.provider == 'google':
            # Handle Google specific data
            pass
        elif sociallogin.account.provider == 'facebook':
            # Handle Facebook specific data
            pass
        elif sociallogin.account.provider == 'github':
            # Handle GitHub specific data
            pass
        
        return super().pre_social_login(request, sociallogin)
    
    def save_user(self, request, sociallogin, form=None):
        # Customize user creation
        user = super().save_user(request, sociallogin, form)
        
        # Set default values for social users
        if not user.profile.bio:
            user.profile.bio = f"Joined via {sociallogin.account.provider.title()}"
            user.profile.save()
        
        return user

def social_login_redirect(request):
    """Handle successful social login redirect"""
    if request.user.is_authenticated:
        messages.success(request, f"Successfully logged in with {request.user.socialaccount_set.first().provider}!")
        
        # Redirect based on user role
        if request.user.is_superuser:
            return redirect('/admin/')
        elif request.user.is_staff:
            return redirect('hospital_admin:dashboard')
        else:
            return redirect('index')
    
    return redirect('login')

def social_login_error(request):
    """Handle social login errors"""
    provider = request.GET.get('provider', 'social provider')
    messages.error(request, f"Failed to login with {provider}. Please try again or use email registration.")
    return redirect('login')

# Custom OAuth adapters for additional configuration
class GoogleOAuth2AdapterCustom(GoogleOAuth2Adapter):
    def get_callback_url(self, request, app):
        return request.build_absolute_uri('/accounts/google/login/callback/')

class FacebookOAuth2AdapterCustom(FacebookOAuth2Adapter):
    def get_callback_url(self, request, app):
        return request.build_absolute_uri('/accounts/facebook/login/callback/')

class GitHubOAuth2AdapterCustom(GitHubOAuth2Adapter):
    def get_callback_url(self, request, app):
        return request.build_absolute_uri('/accounts/github/login/callback/')
