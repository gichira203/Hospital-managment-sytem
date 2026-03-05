from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count, Q, Sum, F, Max
from django.utils import timezone
from datetime import timedelta, datetime
import json
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

from .models import Department, Doctor, Appointment, Service, Payment, Testimonial, Contact

def hospital_admin_required(view_func):
    """Decorator to check if user is hospital admin/staff"""
    def wrapper(request, *args, **kwargs):
        # Check if user is authenticated
        if not request.user.is_authenticated:
            # Only add message if not already on login page to avoid duplicates
            if request.path != '/login/' and request.path != '/login':
                messages.error(request, "You must be logged in to access the hospital admin panel.")
            return redirect('auth:login')
        
        # Check if user is staff/admin
        if not request.user.is_staff:
            # Only add message once per session to avoid duplicates
            message_key = 'admin_permission_denied'
            if message_key not in request.session:
                messages.error(request, "You don't have permission to access the hospital admin panel.")
                request.session[message_key] = True
                request.session.save()  # Ensure session is saved
            return redirect('index')
        
        return view_func(request, *args, **kwargs)
    return wrapper

@login_required
@hospital_admin_required
def dashboard(request):
    """Hospital Admin Dashboard with comprehensive statistics"""
    
    # Get today's date
    today = timezone.now().date()
    
    # Core Statistics
    total_patients = Appointment.objects.values('patient_email').distinct().count()
    total_doctors = Doctor.objects.count()
    appointments_today = Appointment.objects.filter(appointment_date__date=today).count()
    
    # Revenue calculations
    total_revenue = Payment.objects.filter(status='paid').aggregate(Sum('amount'))['amount__sum'] or 0
    today_revenue = Payment.objects.filter(
        status='paid',
        created_at__date=today
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Monthly appointments data for chart (last 6 months)
    monthly_appointments = []
    monthly_labels = []
    
    for i in range(5, -1, -1):
        month_start = timezone.now().date().replace(day=1) - timedelta(days=30*i)
        month_end = (month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        
        count = Appointment.objects.filter(
            appointment_date__date__gte=month_start,
            appointment_date__date__lte=month_end
        ).count()
        
        monthly_appointments.append(count)
        monthly_labels.append(month_start.strftime("%b %Y"))
    
    # Revenue overview data (last 6 months)
    monthly_revenue = []
    for i in range(5, -1, -1):
        month_start = timezone.now().date().replace(day=1) - timedelta(days=30*i)
        month_end = (month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        
        revenue = Payment.objects.filter(
            status='paid',
            created_at__date__gte=month_start,
            created_at__date__lte=month_end
        ).aggregate(Sum('amount'))['amount__sum'] or 0
        
        monthly_revenue.append(float(revenue))
    
    # Recent activities
    recent_appointments = Appointment.objects.select_related('doctor', 'department').order_by('-appointment_date')[:5]
    recent_patients = Appointment.objects.values('patient_name', 'patient_email').distinct().order_by('-appointment_date')[:5]
    
    # Department statistics
    dept_stats = Department.objects.annotate(
        doctor_count=Count('doctors'),
        appointment_count=Count('appointment')
    ).order_by('-appointment_count')[:5]
    
    # Unread messages count
    unread_messages = Contact.objects.filter(status='unread').count()
    
    context = {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'appointments_today': appointments_today,
        'total_revenue': f"{total_revenue:,.2f}",
        'today_revenue': f"{today_revenue:,.2f}",
        'monthly_appointments': json.dumps(monthly_appointments),
        'monthly_labels': json.dumps(monthly_labels),
        'monthly_revenue': json.dumps(monthly_revenue),
        'recent_appointments': recent_appointments,
        'recent_patients': recent_patients,
        'dept_stats': dept_stats,
        'unread_messages': unread_messages,
        'current_year': timezone.now().year,
    }
    
    return render(request, 'hospital_admin/dashboard.html', context)

@login_required
@hospital_admin_required
def patients_list(request):
    """Patients management page"""
    # Get unique patients from appointments
    patients = Appointment.objects.values(
        'patient_name', 'patient_email', 'patient_phone'
    ).annotate(
        appointment_count=Count('id'),
        last_visit=Max('appointment_date')
    ).order_by('-last_visit')
    
    search_query = request.GET.get('search', '')
    if search_query:
        patients = patients.filter(
            Q(patient_name__icontains=search_query) |
            Q(patient_email__icontains=search_query) |
            Q(patient_phone__icontains=search_query)
        )
    
    context = {
        'patients': patients,
        'search_query': search_query,
    }
    
    return render(request, 'hospital_admin/patients.html', context)

@login_required
@hospital_admin_required
def doctors_list(request):
    """Doctors management page"""
    doctors = Doctor.objects.select_related('department').all()
    
    department_filter = request.GET.get('department')
    if department_filter:
        doctors = doctors.filter(department_id=department_filter)
    
    search_query = request.GET.get('search', '')
    if search_query:
        doctors = doctors.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(specialization__icontains=search_query)
        )
    
    departments = Department.objects.all()
    
    context = {
        'doctors': doctors,
        'departments': departments,
        'department_filter': department_filter,
        'search_query': search_query,
    }
    
    return render(request, 'hospital_admin/doctors.html', context)

@login_required
@hospital_admin_required
def appointments_list(request):
    """Appointments management page"""
    appointments = Appointment.objects.select_related('doctor', 'department').order_by('-appointment_date')
    
    # Filters
    status_filter = request.GET.get('status')
    date_filter = request.GET.get('date')
    doctor_filter = request.GET.get('doctor')
    
    if status_filter:
        appointments = appointments.filter(status=status_filter)
    
    if date_filter:
        if date_filter == 'today':
            appointments = appointments.filter(appointment_date__date=timezone.now().date())
        elif date_filter == 'week':
            week_start = timezone.now().date() - timedelta(days=7)
            appointments = appointments.filter(appointment_date__date__gte=week_start)
        elif date_filter == 'month':
            month_start = timezone.now().date().replace(day=1)
            appointments = appointments.filter(appointment_date__date__gte=month_start)
    
    if doctor_filter:
        appointments = appointments.filter(doctor_id=doctor_filter)
    
    search_query = request.GET.get('search', '')
    if search_query:
        appointments = appointments.filter(
            Q(patient_name__icontains=search_query) |
            Q(patient_email__icontains=search_query)
        )
    
    doctors = Doctor.objects.all()
    
    # Calculate status counts
    pending_appointments = appointments.filter(status='pending').count()
    confirmed_appointments = appointments.filter(status='confirmed').count()
    completed_appointments = appointments.filter(status='completed').count()
    
    context = {
        'appointments': appointments,
        'doctors': doctors,
        'status_filter': status_filter,
        'date_filter': date_filter,
        'doctor_filter': doctor_filter,
        'search_query': search_query,
        'pending_appointments': pending_appointments,
        'confirmed_appointments': confirmed_appointments,
        'completed_appointments': completed_appointments,
    }
    
    return render(request, 'hospital_admin/appointments.html', context)

@login_required
@hospital_admin_required
def billing_list(request):
    """Billing and payments management page"""
    payments = Payment.objects.select_related('appointment').order_by('-created_at')
    
    # Filters
    status_filter = request.GET.get('status')
    date_filter = request.GET.get('date')
    
    if status_filter:
        payments = payments.filter(status=status_filter)
    
    if date_filter:
        if date_filter == 'today':
            payments = payments.filter(created_at__date=timezone.now().date())
        elif date_filter == 'week':
            week_start = timezone.now().date() - timedelta(days=7)
            payments = payments.filter(created_at__date__gte=week_start)
        elif date_filter == 'month':
            month_start = timezone.now().date().replace(day=1)
            payments = payments.filter(created_at__date__gte=month_start)
    
    # Calculate totals
    total_revenue = payments.filter(status='paid').aggregate(Sum('amount'))['amount__sum'] or 0
    pending_amount = payments.filter(status='pending').aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'payments': payments,
        'total_revenue': f"{total_revenue:,.2f}",
        'pending_amount': f"{pending_amount:,.2f}",
        'status_filter': status_filter,
        'date_filter': date_filter,
    }
    
    return render(request, 'hospital_admin/billing.html', context)

@login_required
@hospital_admin_required
def pharmacy_list(request):
    """Pharmacy management page"""
    # For demonstration, we'll use services as pharmacy items
    medicines = Service.objects.select_related('department').all()
    
    search_query = request.GET.get('search', '')
    if search_query:
        medicines = medicines.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    department_filter = request.GET.get('department')
    if department_filter:
        medicines = medicines.filter(department_id=department_filter)
    
    departments = Department.objects.all()
    
    # Calculate inventory value
    total_inventory_value = medicines.aggregate(Sum('price'))['price__sum'] or 0
    
    context = {
        'medicines': medicines,
        'departments': departments,
        'department_filter': department_filter,
        'search_query': search_query,
        'total_inventory_value': f"{total_inventory_value:,.2f}",
    }
    
    return render(request, 'hospital_admin/pharmacy.html', context)

@login_required
@hospital_admin_required
def search_global(request):
    """Global search functionality"""
    query = request.GET.get('q', '')
    results = {
        'patients': [],
        'doctors': [],
        'appointments': [],
        'departments': [],
    }
    
    if query:
        # Search patients
        patients = Appointment.objects.filter(
            Q(patient_name__icontains=query) |
            Q(patient_email__icontains=query)
        ).values('patient_name', 'patient_email').distinct()[:5]
        results['patients'] = list(patients)
        
        # Search doctors
        doctors = Doctor.objects.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(specialization__icontains=query)
        )[:5]
        results['doctors'] = [{'id': d.id, 'name': d.name, 'specialization': d.specialization} for d in doctors]
        
        # Search appointments
        appointments = Appointment.objects.filter(
            Q(patient_name__icontains=query) |
            Q(reason__icontains=query)
        ).select_related('doctor', 'department')[:5]
        results['appointments'] = [
            {
                'id': a.id,
                'patient_name': a.patient_name,
                'doctor': a.doctor.name,
                'department': a.department.name,
                'date': a.appointment_date.strftime('%Y-%m-%d %H:%M')
            } for a in appointments
        ]
        
        # Search departments
        departments = Department.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )[:5]
        results['departments'] = [{'id': d.id, 'name': d.name, 'description': d.description} for d in departments]
    
    return JsonResponse(results)

@login_required
@hospital_admin_required
def logout_admin(request):
    """Logout from hospital admin panel"""
    from django.contrib.auth import logout
    logout(request)
    # Clear any admin-related session messages
    if 'admin_permission_denied' in request.session:
        del request.session['admin_permission_denied']
    # Clear welcome message flag
    if 'welcome_shown' in request.session:
        del request.session['welcome_shown']
    request.session.save()  # Ensure session is saved
    messages.success(request, "You have been logged out successfully.")
    return redirect('index')
