from django.contrib import admin
from .models import Department, Service, Doctor, Appointment, Contact, Testimonial, Payment

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']
    ordering = ['name']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'price', 'created_at']
    list_filter = ['department']
    search_fields = ['name', 'description']
    ordering = ['name']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'department', 'experience_years', 'available']
    list_filter = ['department', 'available', 'specialization']
    search_fields = ['name', 'specialization']
    ordering = ['name']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient_name', 'doctor', 'department', 'appointment_date', 'status']
    list_filter = ['status', 'department', 'appointment_date']
    search_fields = ['patient_name', 'doctor__name']
    ordering = ['-appointment_date']
    date_hierarchy = 'appointment_date'

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'email', 'subject']
    ordering = ['-created_at']

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['patient_name', 'rating', 'approved', 'created_at']
    list_filter = ['rating', 'approved']
    search_fields = ['patient_name', 'message']
    ordering = ['-created_at']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['appointment', 'amount', 'payment_method', 'status', 'paid_at']
    list_filter = ['status', 'payment_method', 'paid_at']
    search_fields = ['appointment__patient_name', 'transaction_id']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']
