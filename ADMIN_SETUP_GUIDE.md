# 🏥 Hospital Admin Panel - Setup & Installation Guide

## Prerequisites

- Python 3.8+
- Django 4.2.27
- Pillow (for image uploads)
- SQLite3 database

## Installation Steps

### 1. Update Django Models

The models have been updated to include:
- **Payment Model**: For tracking financial transactions
- **Contact Model Enhancement**: Added status field (unread, read, replied)

These changes are already in `models.py`.

### 2. Run Migrations

Execute the migration to create the Payment table and update Contact model:

```bash
python manage.py migrate
```

This will:
- Create the `Payment` table with proper relationships
- Add `status` field to `Contact` model
- Set up all necessary database indexes

### 3. Create Admin User

If you haven't created a superuser yet:

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. You'll use this to access the admin panel.

### 4. Load Sample Data (Optional)

To populate the database with test data:

```bash
python manage.py create_sample_data
```

This creates sample departments, doctors, services, etc.

### 5. Collect Static Files

Gather all static files (CSS, JS, images):

```bash
python manage.py collectstatic --noinput
```

### 6. Start Development Server

```bash
python manage.py runserver 0.0.0.0:8080
```

## Accessing the Admin Panel

**URL**: `http://localhost:8080/admin-panel/`

**Login**: Use the superuser credentials created in step 3

**Note**: You must be logged in as a staff member to access any admin panel page.

## File Structure Overview

```
hospitalmangmentapp/
├── models.py                    # Updated with Payment model
├── views_admin.py              # All admin views (NEW)
├── urls_admin.py               # Admin URL routing (NEW)
├── admin.py                     # Django admin config (UPDATED)
├── static/
│   ├── css/
│   │   └── admin.css           # Hospital theme styles (NEW)
│   └── js/
│       └── admin.js            # Admin functionality (NEW)
└── templates/
    └── admin/
        ├── base.html           # Master template (NEW)
        ├── dashboard.html      # Dashboard (NEW)
        ├── departments.html    # Department management (NEW)
        ├── doctors.html        # Doctor management (NEW)
        ├── appointments.html   # Appointment management (NEW)
        ├── payments.html       # Payment management (NEW)
        ├── services.html       # Service management (NEW)
        ├── testimonials.html   # Testimonial approval (NEW)
        ├── contacts.html       # Contact messages (NEW)
        └── reports.html        # Analytics & reports (NEW)

hospitalmanagmentsystem/
└── urls.py                      # UPDATED to include admin URLs
```

## Key Features Enabled

### ✅ Dashboard KPIs
- Total doctors count
- Total appointments count
- Total revenue from paid appointments
- Pending payments amount
- 7-day appointment trend chart
- Appointment status distribution chart
- Recent appointments list
- Top departments by appointment count

### ✅ Department Management
- Create, read, update, delete departments
- Department image uploads
- View doctors per department
- View services per department
- Track department appointments

### ✅ Doctor Management
- Complete doctor profiles (name, specialization, experience, education)
- Photo uploads
- Department assignment
- Contact information
- Availability status
- Search and filter by name/specialization
- Department-based filtering

### ✅ Appointment Management
- Full appointment lifecycle (Pending → Confirmed → Completed → Cancelled)
- Patient information tracking
- Doctor and department assignment
- Appointment date/time scheduling
- Automated confirmation status updates
- Filter by status, department, or patient name
- Link to associated payments

### ✅ Payment System
- Record payments with multiple methods:
  - Cash
  - Credit/Debit Card
  - Mobile Money
  - Bank Transfer
- Track payment status (Pending, Paid, Failed, Refunded)
- Transaction ID tracking
- Payment summary metrics
- Filter and search payments
- Invoice generation (placeholder)

### ✅ Service Management
- Create and manage medical services
- Link services to departments
- Set service pricing
- Search and filter services

### ✅ Testimonial Approval Workflow
- View patient testimonials with star ratings
- Approve/reject testimonials before publication
- Filter by approval status and rating
- Delete inappropriate reviews
- Display patient images with testimonials

### ✅ Contact Message Management
- View all contact form submissions
- Status tracking (Unread, Read, Replied)
- Search by name/email
- Reply functionality
- Unread message counter in navigation

### ✅ Analytics & Reports
- Revenue trends (monthly/yearly)
- Appointment analytics
- Doctor performance metrics
- Department financial performance
- Export capabilities (CSV, PDF)
- Date range filtering

## Configuration

### Email Settings (Optional)

To enable email notifications, update `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
ADMIN_EMAIL = 'admin@hospital.com'
```

For Gmail:
1. Enable 2-Step Verification
2. Create an [App Password](https://myaccount.google.com/apppasswords)
3. Use the 16-character password as `EMAIL_HOST_PASSWORD`

### Image Upload Settings

Image uploads are configured with:
- **Max size**: 5MB (recommended)
- **Upload directories**:
  - Doctors: `media/doctors/`
  - Departments: `media/departments/`
  - Testimonials: `media/testimonials/`

To adjust max upload size in Django settings:

```python
# In settings.py
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880
```

## URL Mapping

All admin URLs are prefixed with `/admin-panel/`:

| Page | URL | Purpose |
|------|-----|---------|
| Dashboard | `/admin-panel/` | Main overview |
| Departments | `/admin-panel/departments/` | Manage departments |
| Doctors | `/admin-panel/doctors/` | Manage doctors |
| Appointments | `/admin-panel/appointments/` | Manage appointments |
| Payments | `/admin-panel/payments/` | Manage payments |
| Services | `/admin-panel/services/` | Manage services |
| Testimonials | `/admin-panel/testimonials/` | Approve testimonials |
| Contacts | `/admin-panel/contacts/` | View contact messages |
| Reports | `/admin-panel/reports/` | View analytics |

## Customization

### Changing Hospital Name/Branding

Edit `templates/admin/base.html`:

```html
<div class="sidebar-header">
    <h4 class="mb-0">
        <i class="fas fa-hospital"></i> Your Hospital Name
    </h4>
</div>
```

### Customizing Colors

Edit `static/css/admin.css` `:root` section:

```css
:root {
    --primary-color: #1e88e5;      /* Change to your brand color */
    --secondary-color: #1565c0;
    --success-color: #43a047;
    --warning-color: #f9a825;
    --danger-color: #e53935;
}
```

### Adding New Admin Modules

1. **Create Model** in `models.py`
2. **Create View** in `views_admin.py` with `@admin_required` decorator
3. **Create Template** in `templates/admin/`
4. **Add URL** in `urls_admin.py`
5. **Add Sidebar Link** in `templates/admin/base.html`

Example:

```python
# views_admin.py
@login_required
@admin_required
def new_module(request):
    context = {'unread_count': Contact.objects.filter(status='unread').count()}
    return render(request, 'admin/new_module.html', context)

# urls_admin.py
path('new-module/', admin_views.new_module, name='new-module'),

# templates/admin/base.html sidebar
<a href="{% url 'admin:new-module' %}" class="nav-link">
    <i class="fas fa-icon"></i> New Module
</a>
```

## Security Considerations

### Authentication
- Only authenticated staff members can access admin panel
- Uses Django's built-in authentication system
- Session-based authentication with CSRF protection

### Authorization
- Admin decorator checks `user.is_staff` status
- Can be extended for role-based permissions

### Data Protection
- All sensitive operations require confirmation
- Delete operations have modal confirmations
- Password changes enforced for new accounts
- Audit logs via Django admin

### Input Validation
- Form validation on both client and server
- Phone number regex validation
- Email validation
- Image file type and size restrictions

## Troubleshooting

### Issue: "Admin panel not loading"
**Solution**: 
- Check if user is staff: `user.is_staff = True`
- Verify URLs in main `urls.py`
- Clear browser cache

### Issue: "Static files not loading"
**Solution**:
```bash
python manage.py collectstatic --noinput
```

### Issue: "Images not uploading"
**Solution**:
- Check `MEDIA_ROOT` and `MEDIA_URL` in settings
- Ensure `media/` directory exists
- Check file permissions

### Issue: "Charts not displaying"
**Solution**:
- Verify Chart.js CDN is accessible
- Check browser console for JavaScript errors
- Ensure JSON data format is correct

## Performance Optimization

### Database Queries
- Uses `select_related()` for foreign keys
- Uses `prefetch_related()` for reverse relations
- Implements pagination for large datasets

### Caching (Future Enhancement)
- Cache KPI calculations
- Cache report data
- Implement Redis caching

### Static Files
- CSS and JS are minified
- Images are optimized
- Use CDN for third-party libraries

## Backup & Maintenance

### Database Backup

```bash
python manage.py dumpdata > backup_$(date +%Y%m%d_%H%M%S).json
```

### Database Restore

```bash
python manage.py loaddata backup_20260303_123456.json
```

### Media Files Backup

```bash
tar -czf media_backup_$(date +%Y%m%d).tar.gz media/
```

## Monitoring

### Check Admin Usage
```bash
python manage.py shell
from django.contrib.auth.models import User
User.objects.filter(is_staff=True)
```

### Check Database Size
```bash
python manage.py dbshell
SELECT pg_size_pretty(pg_database_size('database_name'));
```

## Support & Help

- **Documentation**: See `ADMIN_PANEL_DOCUMENTATION.md`
- **Django Docs**: https://docs.djangoproject.com/en/4.2/
- **Bootstrap Docs**: https://getbootstrap.com/docs/5.0/
- **Chart.js**: https://www.chartjs.org/docs/latest/

## Version Info

- **Admin Panel Version**: 1.0
- **Django Version**: 4.2.27
- **Bootstrap Version**: 5.3
- **Chart.js Version**: 3.9.1
- **Font Awesome Version**: 6.4

## Changelog

### Version 1.0 (2026-03-03)
- Initial admin panel release
- Complete CRUD operations for all modules
- Dashboard with KPIs and charts
- Payment system implementation
- Testimonial approval workflow
- Contact message management
- Responsive design for all devices
- Hospital-themed UI with custom CSS

---

**Last Updated**: 2026-03-03  
**Created by**: Hospital Management System Team
