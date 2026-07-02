"""
app/routes/admin.py - Admin Route Blueprint

Full admin panel: dashboard, user management (doctors, patients, staff),
departments, appointments, billing, laboratory, pharmacy,
inventory, rooms, reports, settings, and activity logs.
"""

from flask import Blueprint, render_template
from flask_login import login_required
from app.utils.decorators import admin_required

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Admin dashboard with analytics overview."""
    return render_template('admin/dashboard.html', title='Admin Dashboard')


@admin_bp.route('/doctors')
@login_required
@admin_required
def manage_doctors():
    """Manage all doctors."""
    return render_template('admin/manage_doctors.html', title='Manage Doctors')


@admin_bp.route('/patients')
@login_required
@admin_required
def manage_patients():
    """Manage all patients."""
    return render_template('admin/manage_patients.html', title='Manage Patients')


@admin_bp.route('/staff')
@login_required
@admin_required
def manage_staff():
    """Manage all hospital staff."""
    return render_template('admin/manage_staff.html', title='Manage Staff')


@admin_bp.route('/departments')
@login_required
@admin_required
def departments():
    """Manage hospital departments."""
    return render_template('admin/departments.html', title='Departments')


@admin_bp.route('/appointments')
@login_required
@admin_required
def appointments():
    """Admin view of all appointments."""
    return render_template('admin/appointments.html', title='All Appointments')


@admin_bp.route('/billing')
@login_required
@admin_required
def billing():
    """Admin billing & revenue overview."""
    return render_template('admin/billing.html', title='Billing & Revenue')


@admin_bp.route('/laboratory')
@login_required
@admin_required
def laboratory():
    """Admin laboratory management."""
    return render_template('admin/laboratory.html', title='Laboratory')


@admin_bp.route('/pharmacy')
@login_required
@admin_required
def pharmacy():
    """Admin pharmacy management."""
    return render_template('admin/pharmacy.html', title='Pharmacy')


@admin_bp.route('/inventory')
@login_required
@admin_required
def inventory():
    """Admin inventory management."""
    return render_template('admin/inventory.html', title='Inventory')


@admin_bp.route('/rooms')
@login_required
@admin_required
def rooms():
    """Admin rooms and bed allocation."""
    return render_template('admin/rooms.html', title='Rooms & Beds')


@admin_bp.route('/reports')
@login_required
@admin_required
def reports():
    """Admin system reports and analytics."""
    return render_template('admin/reports.html', title='Reports')


@admin_bp.route('/settings')
@login_required
@admin_required
def settings():
    """Admin system settings."""
    return render_template('admin/settings.html', title='Settings')


@admin_bp.route('/activity-logs')
@login_required
@admin_required
def activity_logs():
    """Admin activity audit logs."""
    return render_template('admin/activity_logs.html', title='Activity Logs')
