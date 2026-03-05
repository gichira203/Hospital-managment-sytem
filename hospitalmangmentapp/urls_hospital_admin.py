from django.urls import path
from . import views_hospital_admin as hospital_admin

app_name = 'hospital_admin'

urlpatterns = [
    # Dashboard
    path('', hospital_admin.dashboard, name='dashboard'),
    
    # Patients Management
    path('patients/', hospital_admin.patients_list, name='patients'),
    
    # Doctors Management
    path('doctors/', hospital_admin.doctors_list, name='doctors'),
    
    # Appointments Management
    path('appointments/', hospital_admin.appointments_list, name='appointments'),
    
    # Billing Management
    path('billing/', hospital_admin.billing_list, name='billing'),
    
    # Pharmacy Management
    path('pharmacy/', hospital_admin.pharmacy_list, name='pharmacy'),
    
    # Global Search
    path('search/', hospital_admin.search_global, name='search'),
    
    # Logout
    path('logout/', hospital_admin.logout_admin, name='logout'),
]
