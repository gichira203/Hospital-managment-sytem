/* ============================================
   HOSPITAL MANAGEMENT ADMIN DASHBOARD JAVASCRIPT
   ============================================ */

document.addEventListener('DOMContentLoaded', function() {
    initializeDashboard();
    initializeSidebar();
    initializeSearch();
    initializeNotifications();
    initializeCharts();
    initializeDropdowns();
    initializeMobileMenu();
    initializeMessages();
});

// ============================================
// SIDEBAR FUNCTIONALITY
// ============================================

function initializeSidebar() {
    const sidebarLinks = document.querySelectorAll('.nav-link');
    const currentPath = window.location.pathname;
    
    // Set active navigation item
    sidebarLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath || 
            (currentPath.includes(link.getAttribute('href')) && link.getAttribute('href') !== '/')) {
            link.classList.add('active');
        }
    });
}

// ============================================
// MOBILE MENU TOGGLE
// ============================================

function initializeMobileMenu() {
    const mobileToggle = document.querySelector('.mobile-menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    const mainContent = document.querySelector('.main-content');
    
    if (mobileToggle) {
        mobileToggle.addEventListener('click', function() {
            sidebar.classList.toggle('active');
            
            // Close sidebar when clicking outside on mobile
            if (window.innerWidth <= 992) {
                document.addEventListener('click', closeSidebarOnClickOutside);
            }
        });
    }
    
    function closeSidebarOnClickOutside(e) {
        if (!sidebar.contains(e.target) && !mobileToggle.contains(e.target)) {
            sidebar.classList.remove('active');
            document.removeEventListener('click', closeSidebarOnClickOutside);
        }
    }
}

// ============================================
// SEARCH FUNCTIONALITY
// ============================================

function initializeSearch() {
    const searchInput = document.querySelector('.search-input');
    const searchBtn = document.querySelector('.search-btn');
    
    if (searchInput && searchBtn) {
        // Search on button click
        searchBtn.addEventListener('click', performSearch);
        
        // Search on Enter key
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                performSearch();
            }
        });
        
        // Live search with debounce
        let searchTimeout;
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                if (this.value.length > 2) {
                    performLiveSearch(this.value);
                }
            }, 300);
        });
    }
}

function performSearch() {
    const searchInput = document.querySelector('.search-input');
    const query = searchInput.value.trim();
    
    if (query) {
        // Redirect to search results or perform AJAX search
        window.location.href = `/hospital-admin/search/?q=${encodeURIComponent(query)}`;
    }
}

function performLiveSearch(query) {
    // Implement live search dropdown
    fetch(`/hospital-admin/search/?q=${encodeURIComponent(query)}`, {
        headers: {
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
    .then(response => response.json())
    .then(data => {
        displaySearchResults(data);
    })
    .catch(error => {
        console.error('Search error:', error);
    });
}

function displaySearchResults(results) {
    // Create and display search results dropdown
    // This is a placeholder - implement based on your design
    console.log('Search results:', results);
}

// ============================================
// NOTIFICATIONS
// ============================================

function initializeNotifications() {
    const notificationWrapper = document.querySelector('.notification-wrapper');
    const notificationBadge = document.querySelector('.notification-badge');
    
    if (notificationWrapper) {
        notificationWrapper.addEventListener('click', function() {
            toggleNotificationDropdown();
        });
        
        // Close notifications when clicking outside
        document.addEventListener('click', function(e) {
            if (!notificationWrapper.contains(e.target)) {
                closeNotificationDropdown();
            }
        });
    }
    
    // Simulate real-time notification updates
    setInterval(updateNotificationCount, 30000); // Update every 30 seconds
}

function toggleNotificationDropdown() {
    const dropdown = document.querySelector('.notification-dropdown');
    if (dropdown) {
        dropdown.classList.toggle('show');
    } else {
        // Create notification dropdown if it doesn't exist
        createNotificationDropdown();
    }
}

function createNotificationDropdown() {
    const dropdown = document.createElement('div');
    dropdown.className = 'notification-dropdown';
    dropdown.innerHTML = `
        <div class="notification-header">
            <h6>Notifications</h6>
            <button class="mark-all-read">Mark all as read</button>
        </div>
        <div class="notification-list">
            <div class="notification-item unread">
                <div class="notification-content">
                    <p><strong>New appointment</strong> - John Doe scheduled an appointment</p>
                    <span class="notification-time">2 minutes ago</span>
                </div>
            </div>
            <div class="notification-item unread">
                <div class="notification-content">
                    <p><strong>Payment received</strong> - KES 5,000 from Jane Smith</p>
                    <span class="notification-time">15 minutes ago</span>
                </div>
            </div>
        </div>
        <div class="notification-footer">
            <a href="/hospital-admin/notifications/">View all notifications</a>
        </div>
    `;
    
    document.querySelector('.notification-wrapper').appendChild(dropdown);
    dropdown.classList.add('show');
}

function closeNotificationDropdown() {
    const dropdown = document.querySelector('.notification-dropdown');
    if (dropdown) {
        dropdown.classList.remove('show');
    }
}

function updateNotificationCount() {
    // Fetch updated notification count from server
    fetch('/hospital-admin/api/notifications/count/')
        .then(response => response.json())
        .then(data => {
            const badge = document.querySelector('.notification-badge');
            if (badge && data.count > 0) {
                badge.textContent = data.count;
                badge.style.display = 'flex';
            } else if (badge) {
                badge.style.display = 'none';
            }
        })
        .catch(error => {
            console.error('Error updating notifications:', error);
        });
}

// ============================================
// CHARTS INITIALIZATION
// ============================================

function initializeCharts() {
    // Initialize Chart.js charts if they exist on the page
    if (typeof Chart !== 'undefined') {
        initMonthlyAppointmentsChart();
        initRevenueChart();
    }
}

function initMonthlyAppointmentsChart() {
    const ctx = document.getElementById('monthlyAppointmentsChart');
    if (!ctx) return;
    
    const data = ctx.dataset.chartData ? JSON.parse(ctx.dataset.chartData) : [];
    const labels = ctx.dataset.chartLabels ? JSON.parse(ctx.dataset.chartLabels) : [];
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Monthly Appointments',
                data: data,
                backgroundColor: 'rgba(30, 136, 229, 0.8)',
                borderColor: 'rgba(30, 136, 229, 1)',
                borderWidth: 2,
                borderRadius: 8,
                barThickness: 40
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 12,
                    borderRadius: 8,
                    titleFont: {
                        size: 14,
                        weight: 'bold'
                    },
                    bodyFont: {
                        size: 13
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        borderDash: [5, 5],
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        font: {
                            size: 12
                        }
                    }
                },
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        font: {
                            size: 12
                        }
                    }
                }
            }
        }
    });
}

function initRevenueChart() {
    const ctx = document.getElementById('revenueChart');
    if (!ctx) return;
    
    const data = ctx.dataset.chartData ? JSON.parse(ctx.dataset.chartData) : [];
    const labels = ctx.dataset.chartLabels ? JSON.parse(ctx.dataset.chartLabels) : [];
    
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Revenue Overview',
                data: data,
                borderColor: 'rgba(67, 160, 71, 1)',
                backgroundColor: 'rgba(67, 160, 71, 0.1)',
                borderWidth: 3,
                fill: true,
                tension: 0.4,
                pointBackgroundColor: 'rgba(67, 160, 71, 1)',
                pointBorderColor: '#fff',
                pointBorderWidth: 2,
                pointRadius: 6,
                pointHoverRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 12,
                    borderRadius: 8,
                    callbacks: {
                        label: function(context) {
                            return 'Revenue: KES ' + context.parsed.y.toLocaleString();
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        borderDash: [5, 5],
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        font: {
                            size: 12
                        },
                        callback: function(value) {
                            return 'KES ' + value.toLocaleString();
                        }
                    }
                },
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        font: {
                            size: 12
                        }
                    }
                }
            }
        }
    });
}

// ============================================
// DROPDOWNS
// ============================================

function initializeDropdowns() {
    const profileDropdown = document.querySelector('.profile-dropdown');
    
    if (profileDropdown) {
        profileDropdown.addEventListener('click', function(e) {
            e.stopPropagation();
            toggleProfileDropdown();
        });
        
        // Close dropdown when clicking outside
        document.addEventListener('click', function(e) {
            if (!profileDropdown.contains(e.target)) {
                closeProfileDropdown();
            }
        });
    }
}

function toggleProfileDropdown() {
    const dropdown = document.querySelector('.profile-dropdown-menu');
    if (dropdown) {
        dropdown.classList.toggle('show');
    } else {
        createProfileDropdown();
    }
}

function createProfileDropdown() {
    const dropdown = document.createElement('div');
    dropdown.className = 'profile-dropdown-menu';
    dropdown.innerHTML = `
        <a href="/hospital-admin/profile/">
            <i class="fas fa-user"></i> Profile
        </a>
        <a href="/hospital-admin/settings/">
            <i class="fas fa-cog"></i> Settings
        </a>
        <hr>
        <a href="/hospital-admin/logout/">
            <i class="fas fa-sign-out-alt"></i> Logout
        </a>
    `;
    
    document.querySelector('.profile-dropdown').appendChild(dropdown);
    dropdown.classList.add('show');
}

function closeProfileDropdown() {
    const dropdown = document.querySelector('.profile-dropdown-menu');
    if (dropdown) {
        dropdown.classList.remove('show');
    }
}

// ============================================
// DASHBOARD INITIALIZATION
// ============================================

function initializeDashboard() {
    // Add smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Add loading states to buttons
    document.querySelectorAll('.btn').forEach(button => {
        button.addEventListener('click', function() {
            if (!this.classList.contains('no-loading')) {
                const originalText = this.innerHTML;
                this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
                this.disabled = true;
                
                // Reset after 2 seconds (adjust as needed)
                setTimeout(() => {
                    this.innerHTML = originalText;
                    this.disabled = false;
                }, 2000);
            }
        });
    });
}

// ============================================
// UTILITY FUNCTIONS
// ============================================

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-KE', {
        style: 'currency',
        currency: 'KES',
        minimumFractionDigits: 0
    }).format(amount);
}

function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

function formatTime(dateString) {
    const options = { hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleTimeString('en-US', options);
}

function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show`;
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.page-content');
    if (container) {
        container.insertBefore(notification, container.firstChild);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (notification.parentNode) {
                notification.remove();
            }
        }, 5000);
    }
}

// ============================================
// TABLE FUNCTIONALITY
// ============================================

function initializeTableFilters() {
    const filterSelects = document.querySelectorAll('.filter-dropdown');
    
    filterSelects.forEach(select => {
        select.addEventListener('change', function() {
            const url = new URL(window.location);
            url.searchParams.set(this.name, this.value);
            window.location = url;
        });
    });
}

function initializeTableSearch() {
    const searchInputs = document.querySelectorAll('.search-box input');
    
    searchInputs.forEach(input => {
        let searchTimeout;
        
        input.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                const url = new URL(window.location);
                if (this.value) {
                    url.searchParams.set('search', this.value);
                } else {
                    url.searchParams.delete('search');
                }
                window.location = url;
            }, 500);
        });
    });
}

// ============================================
// RESPONSIVE HANDLING
// ============================================

window.addEventListener('resize', function() {
    handleResponsiveLayout();
});

function handleResponsiveLayout() {
    const sidebar = document.querySelector('.sidebar');
    const mainContent = document.querySelector('.main-content');
    
    if (window.innerWidth > 992) {
        sidebar.classList.remove('active');
    }
}

// ============================================
// PRINT FUNCTIONALITY
// ============================================

function printTable(tableId) {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    const printWindow = window.open('', '_blank');
    printWindow.document.write(`
        <html>
            <head>
                <title>Print Table</title>
                <style>
                    body { font-family: Arial, sans-serif; margin: 20px; }
                    table { width: 100%; border-collapse: collapse; }
                    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
                    th { background-color: #f2f2f2; }
                </style>
            </head>
            <body>
                ${table.outerHTML}
            </body>
        </html>
    `);
    printWindow.document.close();
    printWindow.print();
}

// ============================================
// EXPORT FUNCTIONALITY
// ============================================

function exportTableToCSV(tableId, filename) {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(row => {
        const cols = row.querySelectorAll('td, th');
        const rowData = Array.from(cols).map(col => {
            let text = col.textContent.trim();
            text = text.replace(/"/g, '""');
            return `"${text}"`;
        });
        csv.push(rowData.join(','));
    });
    
    const csvContent = csv.join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename || 'export.csv';
    a.click();
    window.URL.revokeObjectURL(url);
}

// ============================================
// MESSAGES FUNCTIONALITY
// ============================================

function initializeMessages() {
    const messages = document.querySelectorAll('.admin-message');
    
    messages.forEach((message, index) => {
        // Auto-hide messages after 5 seconds
        setTimeout(() => {
            if (message && message.parentNode) {
                message.style.animation = 'slideOutRight 0.3s ease-out forwards';
                setTimeout(() => {
                    if (message.parentNode) {
                        message.remove();
                    }
                }, 300);
            }
        }, 5000 + (index * 500)); // Stagger the hiding
        
        // Manual close functionality
        const closeBtn = message.querySelector('.btn-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                message.style.animation = 'slideOutRight 0.3s ease-out forwards';
                setTimeout(() => {
                    if (message.parentNode) {
                        message.remove();
                    }
                }, 300);
            });
        }
    });
    
    // Add slide out animation
    const style = document.createElement('style');
    style.textContent = `
        @keyframes slideOutRight {
            from {
                transform: translateX(0);
                opacity: 1;
            }
            to {
                transform: translateX(100%);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
}
