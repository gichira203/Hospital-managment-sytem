# Hospital Management System

A Django-based hospital management system built with Bootstrap 5, featuring functional forms, dynamic content, and email notifications.

## Features

- Responsive hospital website design
- Functional appointment booking system with Django forms
- Contact form with email notifications
- Dynamic content from database (departments, doctors, services, testimonials)
- Modern UI with Bootstrap 5 and custom CSS
- Interactive JavaScript components
- Django admin panel for content management
- Email notifications for appointments and contact submissions
- Search and filtering functionality
- **User Authentication**: registration, login/logout, profile management with appointment history


## New Features Added

### 🩺 Functional Forms
- **Appointment Booking**: Complete Django form with validation, database storage, and email confirmation
- **Contact Form**: Django-powered contact form with admin notifications

### 📧 Email Integration
- Automatic email confirmations for appointments
- Admin notifications for contact submissions
- Configurable SMTP settings (Gmail ready)

### 🗄️ Dynamic Content
- Homepage displays featured departments, doctors, and testimonials from database
- Doctors page with search and department filtering
- Services page with department filtering
- Testimonials page with approved patient reviews

### 🎨 Enhanced UI/UX
- Django form validation with error messages
- Success notifications with Bootstrap alerts
- Improved form styling and user experience

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip
- Django 4.2.27
- Pillow (for image uploads)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /home/ghost/Desktop/hospitalmanagmentsystem
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create sample data (optional):**
   ```bash
   python manage.py create_sample_data
   ```

6. **Create a superuser for admin access:**
   ```bash
   python manage.py createsuperuser
   ```

7. **Configure email settings (optional):**
   Edit `hospitalmanagmentsystem/settings.py` and update:
   ```python
   EMAIL_HOST = 'smtp.gmail.com'  # Your email provider
   EMAIL_HOST_USER = 'your-email@gmail.com'  # Your email
   EMAIL_HOST_PASSWORD = 'your-app-password'  # Your app password
   DEFAULT_FROM_EMAIL = 'your-email@gmail.com'  # Your email
   ADMIN_EMAIL = 'admin@hospital.com'  # Admin email
   ```

8. **Start the development server:**
   ```bash
   python manage.py runserver 0.0.0.0:8080
   ```

### Access the Application

- **Main Website**: http://localhost:8080
- **Admin Panel**: http://localhost:8080/admin

## Project Structure

```
hospitalmanagmentsystem/
├── hospitalmanagmentsystem/     # Main Django project settings
│   ├── settings.py              # Project configuration
│   ├── urls.py                  # Main URL configuration
│   └── wsgi.py                  # WSGI configuration
├── hospitalmangmentapp/         # Main Django app
│   ├── forms.py                 # Django forms
│   ├── models.py                # Database models
│   ├── views.py                 # View functions with form handling
│   ├── urls.py                   # App URL patterns
│   ├── admin.py                  # Admin configuration
│   ├── management/commands/      # Custom management commands
│   ├── static/                   # CSS, JS, images
│   └── templates/               # HTML templates with Django tags
├── manage.py                    # Django management script
├── requirements.txt              # Python dependencies
├── README.md                     # Documentation
└── create_sample_data.py         # Sample data script
```

## Available Pages

### Static Pages
- `/` - Home page with dynamic content
- `/about/` - About the hospital
- `/faq/` - Frequently asked questions
- `/gallery/` - Photo gallery
- `/terms/` - Terms of service
- `/privacy/` - Privacy policy
- `/starter-page/` - Starter page template


### Authentication Pages
- `/register/` – Patient sign-up with profile fields
- `/login/` – Login form for registered users
- `/logout/` – Log out current user
- `/profile/` – View/edit profile and appointment/contact history

### Functional Pages
- `/appointment/` - **Book appointments** (fully functional)
- `/contact/` - **Contact form** (fully functional)
- `/departments/` - Departments listing with database data
- `/department-details/` - Department details
- `/services/` - Services with filtering
- `/service-details/` - Service details
- `/doctors/` - Doctors with search and filtering
- `/testimonials/` - Patient testimonials from database

## Database Models

### Core Models
- **Department**: Hospital departments with descriptions and images
- **Service**: Medical services offered by departments
- **Doctor**: Medical staff with specializations and availability
- **Appointment**: Patient appointment bookings with status tracking
- **Contact**: Contact form submissions
- **Testimonial**: Patient testimonials with approval system

## Form Functionality

### Appointment Form
- Patient name, email, phone validation
- Department and doctor selection
- Date/time picker
- Reason for visit
- Email confirmation with appointment ID
- Database storage with status tracking

### Contact Form
- Name, email, subject, message fields
- Email notification to admin
- Database storage for follow-up
- Success confirmation message

## Admin Panel Features

- **Department Management**: Add/edit departments
- **Service Management**: Manage services by department
- **Doctor Management**: Manage doctors, schedules, availability
- **Appointment Management**: View, confirm, cancel appointments
- **Contact Management**: Review and respond to inquiries
- **Testimonial Management**: Approve/publish patient reviews

## Email Configuration

### Gmail Setup (Recommended)
1. Enable 2-factor authentication on your Gmail account
2. Generate an App Password:
   - Go to Google Account settings
   - Security → 2-Step Verification → App passwords
   - Generate new app password
3. Use the app password in `EMAIL_HOST_PASSWORD`

### Alternative Email Providers
Update settings in `hospitalmanagmentsystem/settings.py`:
- **Outlook**: `smtp-mail.outlook.com:587`
- **Yahoo**: `smtp.mail.yahoo.com:587`
- **SendGrid**: `smtp.sendgrid.net:587`

## Customization

### Adding New Pages
1. Create view in `hospitalmangmentapp/views.py`
2. Add URL pattern in `hospitalmangmentapp/urls.py`
3. Create template in `hospitalmangmentapp/templates/`

### Modifying Forms
Edit `hospitalmangmentapp/forms.py`:
- Add validation rules
- Customize field widgets
- Add custom cleaning methods

### Adding Database Models
1. Define models in `hospitalmangmentapp/models.py`
2. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
3. Register in admin.py for management

## Development Commands

### Database Management
```bash
python manage.py makemigrations      # Create migration files
python manage.py migrate            # Apply migrations
python manage.py createsuperuser   # Create admin user
python manage.py shell            # Django shell
```

### Sample Data
```bash
python manage.py create_sample_data  # Populate with demo data
```

### Static Files
```bash
python manage.py collectstatic      # Collect static files for production
```

## Deployment

### Production Checklist
1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Set up production database (PostgreSQL recommended)
4. Configure static files serving
5. Set up web server (Nginx + Gunicorn recommended)
6. Configure environment variables for sensitive data
7. Set up SSL certificate

### Environment Variables
```bash
export SECRET_KEY='your-secret-key'
export EMAIL_HOST='smtp.gmail.com'
export EMAIL_HOST_USER='your-email@gmail.com'
export EMAIL_HOST_PASSWORD='your-app-password'
```

## Security Features

- CSRF protection on all forms
- SQL injection prevention through Django ORM
- XSS protection with template escaping
- Email validation and sanitization
- Phone number format validation
- Admin panel authentication required

## API Endpoints (Future Enhancement)

The application is structured to easily add API endpoints:
- REST API for appointments
- Mobile app integration ready
- Third-party booking system integration

## Support

For issues and questions:
1. Check Django documentation: https://docs.djangoproject.com/
2. Review admin panel for data management
3. Check server logs for error details
4. Verify email configuration for notification issues

## License

This project uses a hospital website template from BootstrapMade. Please check the license terms for commercial use.

---

**Version**: 2.0 (Enhanced with Django forms and dynamic content)
**Last Updated**: February 2026
