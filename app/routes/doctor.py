"""
app/routes/doctor.py - Doctor Route Blueprint

All doctor-facing pages: dashboard, appointments, patient list,
patient detail, prescriptions, schedule, and messages.
"""

from flask import Blueprint, render_template
from flask_login import login_required
from app.utils.decorators import doctor_required

doctor_bp = Blueprint('doctor', __name__)


from app.services.appointment_service import AppointmentService
from app.models import Patient, Appointment

@doctor_bp.route('/dashboard')
@login_required
@doctor_required
def dashboard():
    """Doctor dashboard overview."""
    todays_appointments = AppointmentService.get_today_for_doctor(current_user.doctor.id)
    # Get distinct patients from upcoming appointments
    upcoming_appts = Appointment.query.filter(
        Appointment.doctor_id == current_user.doctor.id,
        Appointment.status == 'scheduled'
    ).all()
    my_patients = list({appt.patient for appt in upcoming_appts})
    
    return render_template('doctor/dashboard.html', title='Doctor Dashboard', appointments=todays_appointments, patients=my_patients)


@doctor_bp.route('/appointments')
@login_required
@doctor_required
def appointments():
    """Doctor's appointment list."""
    return render_template('doctor/appointments.html', title='My Appointments')


@doctor_bp.route('/patients')
@login_required
@doctor_required
def patients():
    """Doctor's patient list."""
    return render_template('doctor/patients.html', title='My Patients')


@doctor_bp.route('/patients/<int:patient_id>')
@login_required
@doctor_required
def patient_detail(patient_id):
    """Detailed view of a single patient."""
    return render_template('doctor/patient_detail.html', title='Patient Detail', patient_id=patient_id)


@doctor_bp.route('/prescriptions')
@login_required
@doctor_required
def prescriptions():
    """Doctor's prescriptions management."""
    return render_template('doctor/prescriptions.html', title='Prescriptions')


@doctor_bp.route('/schedule')
@login_required
@doctor_required
def schedule():
    """Doctor's schedule / availability management."""
    return render_template('doctor/schedule.html', title='My Schedule')


@doctor_bp.route('/messages')
@login_required
@doctor_required
def messages():
    """Doctor's internal messaging page."""
    return render_template('doctor/messages.html', title='Messages')


@doctor_bp.route('/medical-records')
@login_required
@doctor_required
def medical_records():
    """Doctor medical records shortcut."""
    return render_template('doctor/generic.html', title='Medical Records', description='Doctor medical records module.')


@doctor_bp.route('/lab-requests')
@login_required
@doctor_required
def lab_requests():
    """Doctor lab requests shortcut."""
    return render_template('doctor/generic.html', title='Lab Requests', description='Doctor lab requests module.')
