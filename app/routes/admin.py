"""
app/routes/admin.py - Admin Route Blueprint

Full admin panel: dashboard, user management (doctors, patients, staff),
departments, appointments, billing, laboratory, pharmacy,
inventory, rooms, reports, settings, and activity logs.
"""

from flask import Blueprint, render_template
from flask_login import login_required
from app.models import ActivityLog, Appointment, Department, Doctor, Patient, Role, User, Staff, Bill, Prescription
from app.utils.decorators import admin_required

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Admin dashboard with analytics overview."""
    roles = {role.name: role.id for role in Role.query.all()}
    departments = Department.query.all()
    appointment_counts = [
        Appointment.query.filter_by(department_id=department.id).count()
        for department in departments
    ]

    total_staff = Staff.query.filter_by(is_active=True).count()
    pending_bills = Bill.query.filter(Bill.status.in_(('pending', 'partially_paid'))).count()
    active_prescriptions = Prescription.query.filter_by(status='active').count()

    return render_template(
        'admin/dashboard.html',
        title='Admin Dashboard',
        total_users=User.query.count(),
        total_patients=Patient.query.count(),
        total_doctors=Doctor.query.count(),
        total_appointments=Appointment.query.count(),
        total_staff=total_staff,
        pending_bills=pending_bills,
        active_prescriptions=active_prescriptions,
        patient_count=User.query.filter_by(role_id=roles.get('patient')).count() if roles.get('patient') else 0,
        doctor_count=User.query.filter_by(role_id=roles.get('doctor')).count() if roles.get('doctor') else 0,
        admin_count=User.query.filter_by(role_id=roles.get('admin')).count() if roles.get('admin') else 0,
        staff_count=User.query.filter_by(role_id=roles.get('staff')).count() if roles.get('staff') else 0,
        departments=departments,
        appointment_counts=appointment_counts,
        recent_activity=ActivityLog.query.order_by(ActivityLog.timestamp.desc()).limit(10).all(),
    )


@admin_bp.route('/users')
@login_required
@admin_required
def users():
    """Manage all users."""
    return render_template('admin/users.html', title='Manage Users', users=User.query.all())


@admin_bp.route('/doctors')
@login_required
@admin_required
def doctors():
    """Admin doctors shortcut."""
    return manage_doctors()


@admin_bp.route('/manage-doctors')
@login_required
@admin_required
def manage_doctors():
    """Manage all doctors."""
    doctors_list = Doctor.query.all()
    return render_template('admin/users.html', title='Manage Doctors', users=[d.user for d in doctors_list])


@admin_bp.route('/patients')
@login_required
@admin_required
def patients():
    """Admin patients shortcut."""
    return manage_patients()


@admin_bp.route('/manage-patients')
@login_required
@admin_required
def manage_patients():
    """Manage all patients."""
    patients_list = Patient.query.all()
    return render_template('admin/users.html', title='Manage Patients', users=[p.user for p in patients_list])


@admin_bp.route('/users/<int:id>')
@login_required
@admin_required
def view_user(id):
    """View a user from the admin list."""
    user = User.query.get_or_404(id)
    return render_template('admin/users.html', title='User Details', users=[user])


@admin_bp.route('/staff')
@login_required
@admin_required
def manage_staff():
    """Manage all hospital staff."""
    from app.models import Staff
    staff_list = Staff.query.all()
    return render_template('admin/users.html', title='Manage Staff', users=[s.user for s in staff_list])


@admin_bp.route('/departments')
@login_required
@admin_required
def departments():
    """Manage hospital departments."""
    return render_template('admin/generic.html', title='Departments', description='Department management module.')


@admin_bp.route('/appointments')
@login_required
@admin_required
def appointments():
    """Admin view of all appointments."""
    all_appointments = Appointment.query.order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc()).all()
    return render_template('admin/appointments.html', title='All Appointments', appointments=all_appointments)


@admin_bp.route('/billing')
@login_required
@admin_required
def billing():
    """Admin billing & revenue overview."""
    return render_template('admin/generic.html', title='Billing & Revenue', description='Billing and revenue module.')


@admin_bp.route('/laboratory')
@login_required
@admin_required
def laboratory():
    """Admin laboratory management."""
    return render_template('admin/generic.html', title='Laboratory', description='Laboratory management module.')


@admin_bp.route('/lab-tests')
@login_required
@admin_required
def lab_tests():
    """Admin lab tests shortcut."""
    return render_template('admin/generic.html', title='Lab Tests', description='Lab test management module.')


@admin_bp.route('/pharmacy')
@login_required
@admin_required
def pharmacy():
    """Admin pharmacy management."""
    return render_template('admin/generic.html', title='Pharmacy', description='Pharmacy management module.')


@admin_bp.route('/medicines')
@login_required
@admin_required
def medicines():
    """Admin medicine inventory shortcut."""
    return render_template('admin/generic.html', title='Medicines', description='Medicine inventory module.')


@admin_bp.route('/inventory')
@login_required
@admin_required
def inventory():
    """Admin inventory management."""
    return render_template('admin/generic.html', title='Inventory', description='Inventory management module.')


@admin_bp.route('/rooms')
@login_required
@admin_required
def rooms():
    """Admin rooms and bed allocation."""
    return render_template('admin/generic.html', title='Rooms & Beds', description='Room and bed allocation module.')


@admin_bp.route('/reports')
@login_required
@admin_required
def reports():
    """Admin system reports and analytics."""
    return render_template('admin/generic.html', title='Reports', description='Reports and analytics module.')


@admin_bp.route('/analytics')
@login_required
@admin_required
def analytics():
    """Admin analytics shortcut."""
    return reports()


@admin_bp.route('/settings')
@login_required
@admin_required
def settings():
    """Admin system settings."""
    return render_template('admin/generic.html', title='Settings', description='System settings module.')


@admin_bp.route('/activity-logs')
@login_required
@admin_required
def activity_logs():
    """Admin activity audit logs."""
    return render_template('admin/generic.html', title='Activity Logs', description='Activity audit logs module.')
