from django.urls import path
from . import views_auth as auth_views

app_name = 'auth'

urlpatterns = [
    path('', auth_views.custom_login, name='login'),
    path('logout/', auth_views.custom_logout, name='logout'),
]
