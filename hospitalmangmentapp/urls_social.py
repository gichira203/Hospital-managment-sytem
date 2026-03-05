from django.urls import path, include
from . import views_social

app_name = 'social'

urlpatterns = [
    # Social login URLs will be handled by django-allauth
    # These are just for custom handling if needed
    path('login/redirect/', views_social.social_login_redirect, name='social_login_redirect'),
    path('login/error/', views_social.social_login_error, name='social_login_error'),
]
