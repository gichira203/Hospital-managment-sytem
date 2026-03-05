from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('appointment/', views.appointment, name='appointment'),
    path('contact/', views.contact, name='contact'),
    path('department-details/', views.department_details, name='department_details'),
    path('departments/', views.departments, name='departments'),
    path('doctors/', views.doctors, name='doctors'),
    path('faq/', views.faq, name='faq'),
    path('gallery/', views.gallery, name='gallery'),
    path('service-details/', views.service_details, name='service_details'),
    path('services/', views.services, name='services'),
    path('starter-page/', views.starter_page, name='starter_page'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    # authentication routes
    path('register/', views.register, name='register'),
    path('user-login/', views.user_login, name='user_login'),
    path('user-logout/', views.user_logout, name='user_logout'),
    path('profile/', views.profile, name='profile'),
    # API endpoints
    path('api/user-dashboard-data/', views.user_dashboard_data, name='user_dashboard_data'),
    # admin login redirect
    path('admin-login/', lambda request: redirect('auth:login'), name='admin_login'),
    # social authentication URLs (for custom handling)
    path('social/', include('hospitalmangmentapp.urls_social')),
    # test login page
    path('test-login/', lambda request: render(request, 'test_login.html'), name='test_login'),
]