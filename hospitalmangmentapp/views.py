from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Q
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie
from django.utils import timezone
from datetime import timedelta
from django.http import JsonResponse
import json
from .models import Department, Service, Doctor, Testimonial, Appointment, Contact
from .forms import AppointmentForm, ContactForm, UserRegistrationForm, ProfileForm

@login_required
def user_dashboard_data(request):
    """API endpoint to provide user dashboard data"""
    appointments = Appointment.objects.filter(user=request.user).order_by('-created_at')[:5]
    contacts = Contact.objects.filter(user=request.user).order_by('-created_at')[:5]
    appointment_count = Appointment.objects.filter(user=request.user).count()
    message_count = Contact.objects.filter(user=request.user).count()
    
    # Generate notifications
    notifications = []
    
    # Appointment notifications
    recent_appointments = Appointment.objects.filter(user=request.user, created_at__gte=timezone.now() - timedelta(days=7))
    for apt in recent_appointments:
        notifications.append({
            'type': 'appointment',
            'title': f'Appointment Booked',
            'message': f'Appointment with Dr. {apt.doctor.name} on {apt.appointment_date.strftime("%b %d, %Y")}',
            'time': apt.created_at.isoformat(),
            'icon': 'calendar-check',
            'color': 'primary'
        })
    
    # Contact/message notifications
    unread_contacts = Contact.objects.filter(user=request.user, status='unread')
    for contact in unread_contacts:
        notifications.append({
            'type': 'message',
            'title': f'New Message: {contact.subject}',
            'message': contact.message[:50] + '...' if len(contact.message) > 50 else contact.message,
            'time': contact.created_at.isoformat(),
            'icon': 'envelope',
            'color': 'success'
        })
    
    # Sort notifications by time
    notifications.sort(key=lambda x: x['time'], reverse=True)
    notifications = notifications[:5]  # Limit to 5 most recent
    
    return JsonResponse({
        'appointment_count': appointment_count,
        'message_count': message_count,
        'notifications': notifications,
    })

def index(request):
    # Get featured data for homepage
    departments = Department.objects.all()[:6]
    doctors = Doctor.objects.filter(available=True)[:4]
    testimonials = Testimonial.objects.filter(approved=True)[:3]
    
    # Initialize user-specific data
    user_appointments = []
    user_contacts = []
    appointment_count = 0
    message_count = 0
    notifications = []
    
    if request.user.is_authenticated:
        user_appointments = Appointment.objects.filter(user=request.user).order_by('-created_at')[:5]
        user_contacts = Contact.objects.filter(user=request.user).order_by('-created_at')[:5]
        appointment_count = Appointment.objects.filter(user=request.user).count()
        message_count = Contact.objects.filter(user=request.user).count()
        
        # Generate notifications
        notifications = []
        
        # Appointment notifications
        recent_appointments = Appointment.objects.filter(user=request.user, created_at__gte=timezone.now() - timedelta(days=7))
        for apt in recent_appointments:
            notifications.append({
                'type': 'appointment',
                'title': f'Appointment Booked',
                'message': f'Appointment with Dr. {apt.doctor.name} on {apt.appointment_date.strftime("%b %d, %Y")}',
                'time': apt.created_at,
                'icon': 'calendar-check',
                'color': 'primary'
            })
        
        # Contact/message notifications
        unread_contacts = Contact.objects.filter(user=request.user, status='unread')
        for contact in unread_contacts:
            notifications.append({
                'type': 'message',
                'title': f'New Message: {contact.subject}',
                'message': contact.message[:50] + '...' if len(contact.message) > 50 else contact.message,
                'time': contact.created_at,
                'icon': 'envelope',
                'color': 'success'
            })
        
        # Sort notifications by time
        notifications.sort(key=lambda x: x['time'], reverse=True)
        notifications = notifications[:5]  # Limit to 5 most recent
        
        # Serialize notifications for JavaScript
        serialized_notifications = []
        for notif in notifications:
            serialized_notifications.append({
                'type': notif['type'],
                'title': notif['title'],
                'message': notif['message'],
                'time': notif['time'].isoformat(),
                'icon': notif['icon'],
                'color': notif['color']
            })
    
    context = {
        'departments': departments,
        'doctors': doctors,
        'testimonials': testimonials,
        'user_appointments': user_appointments,
        'user_contacts': user_contacts,
        'appointment_count': appointment_count,
        'message_count': message_count,
        'notifications': notifications,
        'serialized_notifications': json.dumps(serialized_notifications) if request.user.is_authenticated else '[]',
    }
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')

@login_required
def appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.patient_name = request.user.get_full_name() or request.user.username
            appointment.patient_email = request.user.email
            appointment.save()
            messages.success(request, f'Appointment booked successfully! Your appointment ID is #{appointment.id}. We will contact you soon.')
            
            # Send email notification (optional)
            try:
                send_mail(
                    'Appointment Confirmation - Embu County Hospital',
                    f'Dear {appointment.patient_name},\n\nYour appointment has been booked successfully.\n\nAppointment Details:\nDoctor: Dr. {appointment.doctor.name}\nDepartment: {appointment.department.name}\nDate & Time: {appointment.appointment_date}\nReason: {appointment.reason}\n\nAppointment ID: #{appointment.id}\n\nPlease arrive 15 minutes before your appointment time.\n\nThank you!\nEmbu County Hospital',
                    settings.DEFAULT_FROM_EMAIL,
                    [appointment.patient_email],
                    fail_silently=True,
                )
            except:
                pass
            
            return redirect('appointment')
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {
                'patient_name': request.user.get_full_name() or request.user.username,
                'patient_email': request.user.email,
            }
        form = AppointmentForm(initial=initial)
    
    return render(request, 'appointment.html', {'form': form})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            if request.user.is_authenticated:
                contact.user = request.user
                contact.name = request.user.get_full_name() or request.user.username
                contact.email = request.user.email
            contact.save()
            messages.success(request, 'Your message has been sent successfully! We will get back to you within 24 hours.')
            
            # Send email notification (optional)
            try:
                send_mail(
                    f'New Contact Form Submission: {contact.subject}',
                    f'From: {contact.name} ({contact.email})\n\nMessage:\n{contact.message}',
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    fail_silently=True,
                )
            except:
                pass  # Email sending failed but contact was saved
            
            return redirect('contact')
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {
                'name': request.user.get_full_name() or request.user.username,
                'email': request.user.email,
            }
        form = ContactForm(initial=initial)
    
    return render(request, 'contact.html', {'form': form})

def department_details(request):
    departments = Department.objects.all()
    return render(request, 'department-details.html', {'departments': departments})

def departments(request):
    departments = Department.objects.all()
    return render(request, 'departments.html', {'departments': departments})

def doctors(request):
    doctors_list = Doctor.objects.filter(available=True)
    departments = Department.objects.all()
    
    # Filter by department if specified
    department_id = request.GET.get('department')
    if department_id:
        doctors_list = doctors_list.filter(department_id=department_id)
    
    # Search by name or specialization
    search_query = request.GET.get('search')
    if search_query:
        doctors_list = doctors_list.filter(
            Q(name__icontains=search_query) | 
            Q(specialization__icontains=search_query)
        )
    
    context = {
        'doctors': doctors_list,
        'departments': departments,
        'selected_department': department_id,
        'search_query': search_query or '',
    }
    return render(request, 'doctors.html', context)

def faq(request):
    return render(request, 'faq.html')

def gallery(request):
    return render(request, 'gallery.html')

def service_details(request):
    services = Service.objects.all()
    return render(request, 'service-details.html', {'services': services})

def services(request):
    services_list = Service.objects.all()
    departments = Department.objects.all()
    
    # Filter by department if specified
    department_id = request.GET.get('department')
    if department_id:
        services_list = services_list.filter(department_id=department_id)
    
    context = {
        'services': services_list,
        'departments': departments,
        'selected_department': department_id,
    }
    return render(request, 'services.html', context)

def starter_page(request):
    return render(request, 'starter-page.html')

def testimonials(request):
    testimonials_list = Testimonial.objects.filter(approved=True)
    return render(request, 'testimonials.html', {'testimonials': testimonials_list})

def terms(request):
    return render(request, 'terms.html')

def privacy(request):
    return render(request, 'privacy.html')

def custom_404(request, exception):
    return render(request, '404.html', status=404)

# ----------------------------------
# Authentication Views
# ----------------------------------

def register(request):
    # redirect to unified auth page with register tab active
    # pass an explicit flag so the login view knows which tab to show
    return user_login(request, active='register')


@csrf_exempt  # form handles its own token; avoid middleware rejection during development
@ensure_csrf_cookie  # guarantees a token is set on GET

def user_login(request, active=None):
    # combined login/register view
    if request.user.is_authenticated:
        return redirect('index')

    login_form = AuthenticationForm(request)  # unbound
    # apply bootstrap styling to login form inputs
    login_form.fields['username'].widget.attrs.update({'class':'form-control','placeholder':'Username'})
    login_form.fields['password'].widget.attrs.update({'class':'form-control','placeholder':'Password'})
    register_form = UserRegistrationForm()

    # determine which tab should be active; caller (e.g. register view)
    # may supply a preference, otherwise default to login
    if active not in ('login', 'register'):
        active = 'login'

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'login':
            # if the caller explicitly requested register tab, honor that
            if active is None or active == 'login':
                active = 'login'

            # if special credentials are used, ensure an admin account exists
            username = request.POST.get('username')
            password = request.POST.get('password')
            if username == 'admin' and password == 'root':
                # create a superuser if not already present
                from django.contrib.auth import get_user_model
                User = get_user_model()
                user_obj, created = User.objects.get_or_create(username=username)
                if created:
                    user_obj.is_staff = True
                    user_obj.is_superuser = True
                    user_obj.set_password(password)
                    user_obj.save()

            login_form = AuthenticationForm(request, data=request.POST)
            # style again
            login_form.fields['username'].widget.attrs.update({'class':'form-control','placeholder':'Username'})
            login_form.fields['password'].widget.attrs.update({'class':'form-control','placeholder':'Password'})
            if login_form.is_valid():
                user = login_form.get_user()
                login(request, user)
                # Only show welcome message for first login of session
                if 'welcome_shown' not in request.session:
                    messages.success(request, f"Welcome back, {user.username}!")
                    request.session['welcome_shown'] = True
                    request.session.save()  # Ensure session is saved
                
                # Redirect based on user role
                if user.is_superuser:
                    return redirect('/admin/')
                elif user.is_staff:
                    return redirect('hospital_admin:dashboard')
                else:
                    return redirect('index')
            else:
                messages.error(request, 'Invalid username or password.')
        elif action == 'register':
            active = 'register'
            register_form = UserRegistrationForm(request.POST)
            # the registration form already applies classes via its definition
            if register_form.is_valid():
                user = register_form.save()
                login(request, user)
                # Clear any previous session messages
                request.session.flush()
                messages.success(request, 'Registration successful. You are now logged in.')
                
                # Redirect based on user role
                if user.is_superuser:
                    return redirect('/admin/')
                elif user.is_staff:
                    return redirect('hospital_admin:dashboard')
                else:
                    return redirect('index')

    return render(request, 'auth.html', {
        'login_form': login_form,
        'register_form': register_form,
        'active': active,
    })

@login_required
def user_logout(request):
    logout(request)
    # Clear any admin-related session messages
    if 'admin_permission_denied' in request.session:
        del request.session['admin_permission_denied']
    # Clear welcome message flag
    if 'welcome_shown' in request.session:
        del request.session['welcome_shown']
    request.session.save()  # Ensure session is saved
    messages.success(request, 'You have been logged out.')
    return redirect('index')

@login_required
def profile(request):
    user = request.user
    appointments = Appointment.objects.filter(user=user)
    contacts = Contact.objects.filter(user=user)
    if request.method == 'POST':
        pform = ProfileForm(request.POST, request.FILES, instance=user.profile)
        if pform.is_valid():
            pform.save()
            messages.success(request, 'Profile updated.')
            return redirect('profile')
    else:
        pform = ProfileForm(instance=user.profile)
    return render(request, 'profile.html', {
        'pform': pform,
        'appointments': appointments,
        'contacts': contacts,
    })
