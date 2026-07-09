"""
app/routes/appointment.py - Appointment Route Blueprint

Handles appointment booking, calendar view, status management,
cancellation, and rescheduling.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.forms.appointment_forms import BookAppointmentForm, CancelAppointmentForm, RescheduleAppointmentForm
from app.services.appointment_service import AppointmentService
from app.services.doctor_service import DoctorService
from app.models import Doctor, Appointment
from app.extensions import db

appointment_bp = Blueprint('appointment', __name__)


@appointment_bp.route('/')
@login_required
def index():
    """Appointment listing (context-sensitive per role)."""
    if current_user.is_patient():
        appointments = AppointmentService.get_upcoming_for_patient(current_user.patient.id)
    elif current_user.is_doctor():
        appointments = AppointmentService.get_today_for_doctor(current_user.doctor.id)
    else:
        appointments = Appointment.query.all()
    return render_template('patient/appointments.html', title='Appointments', appointments=appointments)


@appointment_bp.route('/book', methods=['GET', 'POST'])
@login_required
def book():
    """Book a new appointment."""
    form = BookAppointmentForm()
    
    # Populate doctor choices
    doctors = Doctor.query.filter_by(is_available=True).all()
    form.doctor_id.choices = [(d.id, f"Dr. {d.user.last_name} ({d.specialization})") for d in doctors]
    
    if form.validate_on_submit():
        if current_user.is_patient():
            try:
                AppointmentService.book(
                    patient_id=current_user.patient.id,
                    doctor_id=form.doctor_id.data,
                    appt_date=form.appointment_date.data,
                    time=form.appointment_time.data,
                    reason=form.reason.data
                )
                flash('Appointment successfully booked.', 'success')
                return redirect(url_for('appointment.index'))
            except Exception as e:
                flash(f'Error booking appointment: {str(e)}', 'danger')
        else:
            flash('Only patients can book appointments directly.', 'warning')
            
    return render_template('patient/book_appointment.html', title='Book Appointment', form=form)


@appointment_bp.route('/<int:appointment_id>')
@login_required
def detail(appointment_id):
    """Appointment detail view."""
    appt = Appointment.query.get_or_404(appointment_id)
    return render_template('patient/appointments.html', title='Appointment Detail', appointment_id=appointment_id, appt=appt)


@appointment_bp.route('/<int:appointment_id>/cancel', methods=['POST'])
@login_required
def cancel(appointment_id):
    """Cancel an appointment."""
    AppointmentService.cancel(appointment_id)
    flash('Appointment cancelled.', 'info')
    return redirect(url_for('appointment.index'))


@appointment_bp.route('/<int:appointment_id>/reschedule', methods=['GET', 'POST'])
@login_required
def reschedule(appointment_id):
    """Reschedule an existing appointment."""
    appt = Appointment.query.get_or_404(appointment_id)
    form = RescheduleAppointmentForm(obj=appt)
    if form.validate_on_submit():
        AppointmentService.reschedule(appointment_id, form.appointment_date.data, form.appointment_time.data)
        flash('Appointment rescheduled.', 'success')
        return redirect(url_for('appointment.index'))
    return render_template('patient/reschedule_appointment.html', title='Reschedule Appointment', form=form, appt=appt)


@appointment_bp.route('/available-slots')
@login_required
def available_slots():
    """Return available slots for a doctor and date."""
    doctor_id = request.args.get('doctor_id', type=int)
    date_value = request.args.get('date')
    if not doctor_id or not date_value:
        return jsonify({'message': 'doctor_id and date are required'}), 400
    try:
        from datetime import datetime
        selected_date = datetime.strptime(date_value, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'message': 'date must be in YYYY-MM-DD format'}), 400

    slots = DoctorService.get_availability(doctor_id, selected_date)
    return jsonify({
        'doctor_id': doctor_id,
        'date': date_value,
        'available_slots': slots
    }), 200
