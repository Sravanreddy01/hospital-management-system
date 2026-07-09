"""
app/routes/patient.py - Patient Route Blueprint

All patient-facing pages: dashboard, profile, appointments,
medical records, prescriptions, lab reports, billing, and feedback.
"""

from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.utils.decorators import patient_required

patient_bp = Blueprint('patient', __name__)


from app.services.appointment_service import AppointmentService
from app.models import MedicalRecord, Prescription, Bill

@patient_bp.route('/dashboard')
@login_required
@patient_required
def dashboard():
    """Patient dashboard overview."""
    patient_id = current_user.patient.id
    upcoming_appointments = AppointmentService.get_upcoming_for_patient(patient_id)
    medical_records = MedicalRecord.query.filter_by(patient_id=patient_id).order_by(
        MedicalRecord.created_at.desc()
    ).all()
    active_prescriptions = Prescription.query.filter_by(
        patient_id=patient_id,
        status='active'
    ).order_by(Prescription.prescribed_at.desc()).all()
    unpaid_bills = Bill.query.filter(
        Bill.patient_id == patient_id,
        Bill.status.in_(('pending', 'partially_paid'))
    ).order_by(Bill.created_at.desc()).all()

    return render_template(
        'patient/dashboard.html',
        title='My Dashboard',
        upcoming_appointments=upcoming_appointments,
        medical_records=medical_records,
        active_prescriptions=active_prescriptions,
        unpaid_bills=unpaid_bills
    )


@patient_bp.route('/profile')
@login_required
@patient_required
def profile():
    """Patient profile page."""
    return render_template('patient/generic.html', title='My Profile', description='Patient profile module.')


@patient_bp.route('/appointments')
@login_required
@patient_required
def appointments():
    """Patient appointments list."""
    return render_template('patient/appointments.html', title='My Appointments')


@patient_bp.route('/book-appointment')
@login_required
@patient_required
def book_appointment():
    """Patient appointment booking shortcut."""
    return render_template('patient/appointments.html', title='Book Appointment')


@patient_bp.route('/medical-records')
@login_required
@patient_required
def medical_records():
    """Patient medical records page."""
    return render_template('patient/medical_records.html', title='My Medical Records')


@patient_bp.route('/prescriptions')
@login_required
@patient_required
def prescriptions():
    """Patient prescriptions list."""
    return render_template('patient/prescriptions.html', title='My Prescriptions')


@patient_bp.route('/lab-reports')
@login_required
@patient_required
def lab_reports():
    """Patient lab reports page."""
    return render_template('patient/generic.html', title='My Lab Reports', description='Patient lab reports module.')


@patient_bp.route('/billing')
@login_required
@patient_required
def billing():
    """Patient billing and payment history."""
    return render_template('patient/generic.html', title='My Bills', description='Patient billing module.')


@patient_bp.route('/feedback')
@login_required
@patient_required
def feedback():
    """Patient feedback submission page."""
    return render_template('patient/generic.html', title='Feedback', description='Patient feedback module.')
