/* ============================================
   HOSPITAL ADMIN PANEL - JAVASCRIPT
   ============================================ */

document.addEventListener('DOMContentLoaded', function() {
    initializeTooltips();
    initializeConfirmDialogs();
    initializeSearchForm();
});

/* ============================================
   TOOLTIPS & POPOVERS
   ============================================ */

function initializeTooltips() {
    // Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/* ============================================
   CONFIRM DIALOGS
   ============================================ */

function initializeConfirmDialogs() {
    document.querySelectorAll('[data-confirm]').forEach(function(element) {
        element.addEventListener('click', function(e) {
            if (!confirm(this.dataset.confirm)) {
                e.preventDefault();
            }
        });
    });
}

/* ============================================
   SEARCH FORM
   ============================================ */

function initializeSearchForm() {
    const searchInput = document.querySelector('.search-input');
    if (!searchInput) return;

    searchInput.addEventListener('focus', function() {
        this.parentElement.classList.add('search-active');
    });

    searchInput.addEventListener('blur', function() {
        this.parentElement.classList.remove('search-active');
    });
}

/* ============================================
   TOAST NOTIFICATIONS
   ============================================ */

function showToast(message, type = 'success') {
    const toastHTML = `
        <div class="toast align-items-center text-white bg-${type} border-0" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;

    const toastContainer = document.getElementById('toastContainer') || createToastContainer();
    const toastElement = document.createElement('div');
    toastElement.innerHTML = toastHTML;
    toastContainer.appendChild(toastElement.firstElementChild);

    const toast = new bootstrap.Toast(toastElement.firstElementChild);
    toast.show();

    toastElement.firstElementChild.addEventListener('hidden.bs.toast', function() {
        this.remove();
    });
}

function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toastContainer';
    container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
    document.body.appendChild(container);
    return container;
}

/* ============================================
   TABLE UTILITIES
   ============================================ */

function selectAll(checkboxId) {
    const masterCheckbox = document.getElementById(checkboxId);
    const tableCheckboxes = document.querySelectorAll('input[name="selected_items"]:not(#' + checkboxId + ')');

    tableCheckboxes.forEach(checkbox => {
        checkbox.checked = masterCheckbox.checked;
    });

    updateBulkActionButtons();
}

function updateBulkActionButtons() {
    const selectedCheckboxes = document.querySelectorAll('input[name="selected_items"]:checked');
    const bulkActionButtons = document.querySelectorAll('[data-bulk-action]');

    if (selectedCheckboxes.length > 0) {
        bulkActionButtons.forEach(btn => btn.disabled = false);
    } else {
        bulkActionButtons.forEach(btn => btn.disabled = true);
    }
}

/* ============================================
   FORM VALIDATION
   ============================================ */

function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return true;

    const requiredFields = form.querySelectorAll('[required]');
    let isValid = true;

    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.classList.add('is-invalid');
            isValid = false;
        } else {
            field.classList.remove('is-invalid');
        }
    });

    return isValid;
}

/* ============================================
   COPY TO CLIPBOARD
   ============================================ */

function copyToClipboard(text, elementId) {
    navigator.clipboard.writeText(text).then(function() {
        const button = document.getElementById(elementId);
        const originalHTML = button.innerHTML;
        button.innerHTML = '<i class="fas fa-check"></i> Copied!';
        setTimeout(function() {
            button.innerHTML = originalHTML;
        }, 2000);
    });
}

/* ============================================
   MODAL UTILITIES
   ============================================ */

function openModal(modalId) {
    const modal = new bootstrap.Modal(document.getElementById(modalId));
    modal.show();
}

function closeModal(modalId) {
    const modal = bootstrap.Modal.getInstance(document.getElementById(modalId));
    if (modal) modal.hide();
}

/* ============================================
   DATE & TIME FORMATTING
   ============================================ */

function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

function formatTime(timeString) {
    const options = { hour: '2-digit', minute: '2-digit' };
    return new Date(timeString).toLocaleTimeString('en-US', options);
}

/* ============================================
   RESPONSIVE SIDEBAR TOGGLE
   ============================================ */

function toggleSidebar() {
    const sidebar = document.querySelector('.sidebar');
    if (sidebar) {
        sidebar.classList.toggle('active');
    }
}

/* ============================================
   EXPORT UTILITIES
   ============================================ */

function exportTableToCSV(tableId, filename = 'export.csv') {
    const table = document.getElementById(tableId);
    if (!table) return;

    let csv = [];
    const rows = table.querySelectorAll('tr');

    rows.forEach(row => {
        const cells = row.querySelectorAll('td, th');
        const rowData = Array.from(cells).map(cell => {
            let text = cell.textContent.trim();
            text = text.replace(/"/g, '""'); // Escape quotes
            return `"${text}"`;
        }).join(',');
        csv.push(rowData);
    });

    downloadCSV(csv.join('\n'), filename);
}

function downloadCSV(csv, filename) {
    const link = document.createElement('a');
    link.href = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv);
    link.download = filename;
    link.click();
}

/* ============================================
   FILTER FORM AUTO-SUBMIT
   ============================================ */

function initializeAutoSubmitFilters() {
    const filterSelects = document.querySelectorAll('.filter-select');
    filterSelects.forEach(select => {
        select.addEventListener('change', function() {
            this.form.submit();
        });
    });
}

/* ============================================
   REAL-TIME SEARCH
   ============================================ */

function initializeRealTimeSearch(inputId, tableId, columnIndices = []) {
    const searchInput = document.getElementById(inputId);
    const table = document.getElementById(tableId);

    if (!searchInput || !table) return;

    searchInput.addEventListener('keyup', function() {
        const query = this.value.toLowerCase();
        const rows = table.querySelectorAll('tbody tr');

        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(query) ? '' : 'none';
        });
    });
}

/* ============================================
   INITIALIZE ON DOCUMENT READY
   ============================================ */

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeAutoSubmitFilters);
} else {
    initializeAutoSubmitFilters();
}
