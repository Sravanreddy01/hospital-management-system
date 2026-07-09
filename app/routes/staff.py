"""
app/routes/staff.py - Staff Route Blueprint

Staff portal: dashboard, patient management, appointments,
and front-desk operations. Staff can view all patient details
but do not have full admin privileges.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.utils.decorators import staff_required

staff_bp = Blueprint('staff', __name__)


@staff_bp.route('/dashboard')
@login_required
@staff_required
def dashboard():
    """Staff dashboard overview."""
    from app.models import Appointment, Patient, Doctor, Staff, ActivityLog
    from datetime import date, datetime

    today_appointments = Appointment.query.filter_by(
        appointment_date=date.today()
    ).order_by(Appointment.appointment_time).all()

    total_patients = Patient.query.count()
    total_doctors = Doctor.query.count()
    pending_appointments = Appointment.query.filter(
        Appointment.status.in_(('scheduled', 'pending'))
    ).count()
    total_staff = Staff.query.filter_by(is_active=True).count()
    start_of_today = datetime.combine(date.today(), datetime.min.time())
    checked_in_today = ActivityLog.query.filter(
        ActivityLog.entity_type == 'attendance',
        ActivityLog.action == 'check_in',
        ActivityLog.timestamp >= start_of_today
    ).count()

    return render_template(
        'staff/dashboard.html',
        title='Staff Dashboard',
        today_appointments=today_appointments,
        total_patients=total_patients,
        total_doctors=total_doctors,
        pending_appointments=pending_appointments,
        total_staff=total_staff,
        checked_in_today=checked_in_today
    )


@staff_bp.route('/attendance/check-in', methods=['POST'])
@login_required
@staff_required
def check_in():
    """Record staff attendance for the current day."""
    from app.models import ActivityLog
    from app.extensions import db
    from datetime import date, datetime

    start_of_today = datetime.combine(date.today(), datetime.min.time())
    existing = ActivityLog.query.filter(
        ActivityLog.user_id == current_user.id,
        ActivityLog.entity_type == 'attendance',
        ActivityLog.action == 'check_in',
        ActivityLog.timestamp >= start_of_today
    ).first()
    if existing:
        flash('Attendance already marked for today.', 'info')
    else:
        db.session.add(ActivityLog(
            action='check_in',
            entity_type='attendance',
            user_id=current_user.id,
            description=f'{current_user.get_full_name()} checked in'
        ))
        db.session.commit()
        flash('Attendance marked successfully.', 'success')
    return redirect(url_for('staff.dashboard'))


@staff_bp.route('/patients')
@login_required
@staff_required
def patients():
    """View all patient records."""
    from app.models import Patient
    all_patients = Patient.query.all()
    return render_template('staff/patients.html', title='Patient Records', patients=all_patients)


@staff_bp.route('/patients/<int:patient_id>')
@login_required
@staff_required
def view_patient(patient_id):
    """View a single patient's details."""
    from app.models import Patient, Appointment, MedicalRecord
    patient = Patient.query.get_or_404(patient_id)
    appointments = Appointment.query.filter_by(patient_id=patient_id).order_by(
        Appointment.appointment_date.desc()
    ).all()
    records = MedicalRecord.query.filter_by(patient_id=patient_id).order_by(
        MedicalRecord.created_at.desc()
    ).limit(10).all()
    return render_template(
        'staff/patient_detail.html',
        title=f'Patient: {patient.user.get_full_name()}',
        patient=patient,
        appointments=appointments,
        records=records,
    )


@staff_bp.route('/appointments')
@login_required
@staff_required
def appointments():
    """View and manage all appointments (front-desk)."""
    from app.models import Appointment
    all_appointments = Appointment.query.order_by(
        Appointment.appointment_date.desc(),
        Appointment.appointment_time.desc()
    ).all()
    return render_template('staff/appointments.html', title='Manage Appointments', appointments=all_appointments)


@staff_bp.route('/doctors')
@login_required
@staff_required
def doctors():
    """View all doctors (read-only for staff)."""
    from app.models import Doctor
    all_doctors = Doctor.query.all()
    return render_template('staff/doctors.html', title='Our Doctors', doctors=all_doctors)
