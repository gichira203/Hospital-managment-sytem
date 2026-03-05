# Hospital Management System - Admin Panel Documentation

## 🎛️ Admin Panel Overview

The Hospital Management System includes a comprehensive, hospital-grade admin panel for managing all aspects of the hospital operations. The admin panel is built with Django, Bootstrap 5, and a custom CSS design system.

## 🚀 Quick Start

### Accessing the Admin Panel

1. **URL**: `http://localhost:8080/admin-panel/`
2. **Admin Account Required**: You must be logged in as a staff member
3. **Create Admin Account**:
   ```bash
   python manage.py createsuperuser
   ```

### Default Admin Modules

The admin panel is organized into the following modules:

## 📊 Admin Modules

### 1. **Dashboard** (`/admin-panel/`)
The main dashboard provides:
- **Key Performance Indicators (KPIs)**:
  - Total Doctors
  - Total Appointments
  - Total Revenue
  - Pending Payments
- **Charts**:
  - Appointment trends (Last 7 days line chart)
  - Appointment status distribution (Doughnut chart)
- **Recent Data**:
  - Latest appointments
  - New messages/contacts
  - Top departments by appointment count

### 2. **Departments** (`/admin-panel/departments/`)
Manage hospital departments:
- **Features**:
  - Add new departments with image uploads
  - View department details
  - Edit department information
  - Delete departments
  - See associated doctors and services
  - Track department appointments

### 3. **Doctors** (`/admin-panel/doctors/`)
Manage medical staff:
- **Features**:
  - Create/edit/delete doctor profiles
  - Manage specializations
  - Track experience years and education
  - Contact information management
  - Availability status toggle
  - Search and filter by name, specialization, or department
  - Profile image upload

### 4. **Appointments** (`/admin-panel/appointments/`)
Complete appointment management:
- **Features**:
  - View all appointments with status tracking
  - Create new appointments
  - Confirm pending appointments
  - Update appointment status (Pending → Confirmed → Completed → Cancelled)
  - Filter by status, department, or patient name
  - View appointment details and associated payments
  - Automatic email notifications

**Status Workflow**:
- **Pending** (Yellow): New appointments awaiting confirmation
- **Confirmed** (Blue): Admin confirmed appointments
- **Completed** (Green): Finished appointments
- **Cancelled** (Red): Cancelled appointments

### 5. **Payments** (`/admin-panel/payments/`)
Financial management system:
- **Features**:
  - Record payments for appointments
  - Support multiple payment methods:
    - Cash
    - Credit/Debit Card
    - Mobile Money
    - Bank Transfer
  - Track payment status (Pending, Paid, Failed, Refunded)
  - Generate invoices (PDF)
  - View transaction IDs
  - Payment summary cards:
    - Total Revenue
    - Paid Today
    - Pending Payments
    - Failed Transactions
  - Filter and search payments
  - Export payment reports

### 6. **Services** (`/admin-panel/services/`)
Manage medical services:
- **Features**:
  - Create service offerings
  - Link services to departments
  - Set service pricing
  - Track service descriptions
  - Edit and delete services

### 7. **Testimonials** (`/admin-panel/testimonials/`)
Manage patient reviews:
- **Features**:
  - View all testimonials with ratings (1-5 stars)
  - Approval workflow for quality control
  - Filter by approval status and rating
  - Display testimonial cards with patient images
  - Delete inappropriate testimonials
  - Approved testimonials appear on public website

### 8. **Contacts** (`/admin-panel/contacts/`)
Manage contact form submissions:
- **Features**:
  - View all contact messages
  - Track message status (Unread, Read, Replied)
  - Highlight unread messages
  - Search by name or email
  - Reply to messages (status tracking)
  - Delete messages
  - Unread counter in navbar

## 🎨 Design System

### Color Scheme (Hospital Theme)

```css
Primary Color:    #1e88e5 (Blue) - Main actions, confirmed items
Secondary Color:  #1565c0 (Dark Blue) - Hover states
Success Color:    #43a047 (Green) - Completed, paid items
Warning Color:    #f9a825 (Yellow) - Pending items
Danger Color:     #e53935 (Red) - Cancelled, failed items
Info Color:       #0097a7 (Cyan) - Information badges
Light Background: #f4f6f9 (Off-white) - Page background
Card Background:  #ffffff (White) - Card backgrounds
```

### Layout Structure

```
┌─────────────────────────────────────────────────────────┐
│ Sidebar                │ Top Navbar (Search + Icons)   │
│ (260px fixed)         │                                 │
├─────────────────────────────────────────────────────────┤
│                       │ Page Header + Breadcrumb        │
│                       ├─────────────────────────────────┤
│                       │                                 │
│                       │ Dynamic Page Content            │
│                       │ (Cards, Tables, Charts)         │
│                       │                                 │
│                       └─────────────────────────────────┘
└─────────────────────────────────────────────────────────┘
```

### Sidebar Navigation

```
Dashboard
Departments
Doctors
Appointments
Payments
Services
Testimonials
Contacts
Users (Placeholder)
Reports
─────────────────
Logout
```

## 📱 Responsive Design

The admin panel is fully responsive:

- **Desktop** (≥992px): Fixed sidebar with full content area
- **Tablet** (768px - 991px): Collapsible sidebar
- **Mobile** (<768px): Slide-out sidebar menu, optimized layouts

## 🔐 Security Features

1. **Staff Authentication**: Only authenticated staff members can access the admin panel
2. **Role-Based Access**: Admin decorator checks staff status
3. **CSRF Protection**: All forms include CSRF tokens
4. **Delete Confirmations**: Modal confirmations before destructive actions
5. **Uneditable Paid Payments**: Prevents accidental modifications to completed payments

## 📋 Data Models Used

### Core Models

- **Department**: Hospital departments and specialties
- **Doctor**: Medical staff profiles with credentials
- **Appointment**: Patient appointments with status tracking
- **Service**: Medical services offered by departments
- **Payment**: Financial records linked to appointments
- **Testimonial**: Patient reviews with approval workflow
- **Contact**: Inquiry form submissions

### Model Relationships

```
Department
  ├─ Doctor (One-to-Many)
  ├─ Service (One-to-Many)
  └─ Appointment (One-to-Many)

Doctor
  ├─ Department (Foreign Key)
  └─ Appointment (One-to-Many)

Appointment
  ├─ Department (Foreign Key)
  ├─ Doctor (Foreign Key)
  └─ Payment (One-to-One)
```

## 🛠️ Technical Implementation

### File Structure

```
templates/admin/
├── base.html                 # Master template with sidebar
├── dashboard.html           # Dashboard with KPIs and charts
├── departments.html         # Department listing
├── doctors.html             # Doctor listing and filters
├── appointments.html        # Appointment management
├── payments.html            # Payment management
├── services.html            # Services listing
├── testimonials.html        # Testimonial approval
├── contacts.html            # Contact messages
└── reports.html             # Analytics dashboard

static/
├── css/
│   └── admin.css            # Custom hospital theme styles
└── js/
    └── admin.js             # Admin panel functionality
```

### View Functions

Admin views are in `views_admin.py`:

```python
- dashboard()              # Dashboard view
- departments_list()       # List departments
- department_create()      # Create department
- department_edit()        # Edit department
- department_delete()      # Delete department
- doctors_list()          # List doctors with filters
- doctor_create()         # Create doctor
- appointments_list()     # List appointments with filters
- payments_list()         # List payments with summary
- payment_create()        # Record new payment
- testimonials_list()     # List testimonials
- testimonial_approve()   # Approve testimonial
- contacts_list()         # List contact messages
- reports()               # Analytics dashboard
```

### URL Routing

Admin URLs are in `urls_admin.py`:

```
/admin-panel/                              → Dashboard
/admin-panel/departments/                  → Departments List
/admin-panel/departments/create/           → Create Department
/admin-panel/departments/<id>/             → Department Detail
/admin-panel/doctors/                      → Doctors List
/admin-panel/appointments/                 → Appointments List
/admin-panel/payments/                     → Payments List
/admin-panel/payments/create/              → Record Payment
/admin-panel/testimonials/                 → Testimonials List
/admin-panel/contacts/                     → Contacts List
/admin-panel/reports/                      → Reports Dashboard
```

## 🎯 Key Features

### 1. **Data Filtering & Search**
- Global search functionality
- Department-based filtering
- Status filtering
- Real-time search in tables
- Date range filtering for reports

### 2. **Charts & Visualizations**
- Line charts for trends
- Doughnut charts for distribution
- Bar charts for comparisons
- Real-time data updates using Chart.js

### 3. **Form Management**
- Client-side validation
- Bootstrap-styled form controls
- Image upload support
- Date-time pickers for appointments
- Phone number validation with regex

### 4. **Notification System**
- Unread message counter in navbar
- Toast notifications for actions
- Success/error alerts
- Message status tracking (Unread/Read/Replied)

### 5. **Batch Operations** (Future Enhancement)
- Bulk status updates
- Bulk email sending
- Bulk export functionality

## 📈 Analytics & Reporting

The **Reports** module provides:

- **Revenue Reports**: Monthly/yearly trends
- **Appointment Analytics**: Completion rates, trends
- **Doctor Performance**: Metrics per doctor
- **Department Analytics**: Performance comparison
- **Export Options**: CSV, PDF, Excel formats

## 🔄 Workflow Example: Appointment Management

1. **Patient Books** → Appointment created (Status: Pending)
2. **Admin Reviews** → Confirms or modifies (Status: Confirmed)
3. **Admin Records Payment** → Creates Payment record
4. **After Visit** → Mark as Completed (Status: Completed)
5. **Patient Reviews** → Testimonial submitted
6. **Admin Approves** → Shows on public website

## 🚀 Future Enhancements

- [ ] Invoice PDF generation
- [ ] Email template customization
- [ ] Appointment reminders (SMS/Email)
- [ ] Advanced analytics with date ranges
- [ ] User management page (staff roles)
- [ ] Activity logs
- [ ] Backup functionality
- [ ] Custom reports builder

## 📚 CSS Classes Reference

### Cards
- `.card-custom` - Standard admin card with shadow
- `.kpi-card` - KPI metric cards with icons

### Badges
- `.badge-pending` - Yellow pending status
- `.badge-confirmed` - Blue confirmed status
- `.badge-completed` - Green completed status
- `.badge-cancelled` - Red cancelled status
- `.badge-paid` - Green paid status
- `.badge-failed` - Red failed status

### Buttons
- `.btn-primary` - Main action button
- `.btn-outline-primary` - Secondary action
- `.btn-sm` - Small button size

### Tables
- `.table-light` - Light row background
- `.table-hover` - Hover effect on rows

## 🔗 Integration Points

The admin panel integrates with:

1. **Django ORM**: Database operations via models
2. **Django Forms**: Form validation and rendering
3. **Bootstrap 5**: Responsive UI framework
4. **Chart.js**: Interactive charts
5. **Font Awesome**: Icon library
6. **Inter Font**: Typography

## 💡 Development Tips

### Adding a New Admin Module

1. Create model in `models.py`
2. Create view in `views_admin.py`
3. Create template in `templates/admin/`
4. Add URL in `urls_admin.py`
5. Add sidebar link in `base.html`
6. Create CSS if needed in `admin.css`

### Styling New Elements

Use the CSS variable system:

```css
.my-element {
    background: var(--primary-color);
    box-shadow: var(--shadow-light);
    border-color: var(--border-color);
}
```

## 🐛 Troubleshooting

### Admin Panel Not Loading

1. Check authentication: `user.is_staff` must be `True`
2. Verify URLs configured in main `urls.py`
3. Check static files: `python manage.py collectstatic`

### Charts Not Displaying

1. Ensure Chart.js CDN is loaded
2. Check console for JavaScript errors
3. Verify data format is JSON-compatible

### Styling Issues

1. Clear browser cache (Ctrl+Shift+Delete)
2. Run `python manage.py collectstatic --noinput`
3. Check for CSS conflicts in browser DevTools

## 📞 Support & Documentation

For more information:

- [Django Admin Documentation](https://docs.djangoproject.com/en/4.2/ref/contrib/admin/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [Chart.js Documentation](https://www.chartjs.org/docs/latest/)

---

**Version**: 1.0  
**Last Updated**: 2026-03-03  
**Created for**: Hospital Management System
