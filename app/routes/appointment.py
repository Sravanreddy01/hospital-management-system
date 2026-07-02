"""
app/routes/appointment.py - Appointment Route Blueprint

Handles appointment booking, calendar view, status management,
cancellation, and rescheduling.
"""

from flask import Blueprint, render_template
from flask_login import login_required

appointment_bp = Blueprint('appointment', __name__)


@appointment_bp.route('/')
@login_required
def index():
    """Appointment listing (context-sensitive per role)."""
    return render_template('patient/appointments.html', title='Appointments')


@appointment_bp.route('/book', methods=['GET', 'POST'])
@login_required
def book():
    """Book a new appointment."""
    return render_template('patient/appointments.html', title='Book Appointment')


@appointment_bp.route('/<int:appointment_id>')
@login_required
def detail(appointment_id):
    """Appointment detail view."""
    return render_template('patient/appointments.html', title='Appointment Detail', appointment_id=appointment_id)


@appointment_bp.route('/<int:appointment_id>/cancel', methods=['POST'])
@login_required
def cancel(appointment_id):
    """Cancel an appointment."""
    # Placeholder — service logic added in Phase 3
    return render_template('patient/appointments.html', title='Appointments')


@appointment_bp.route('/<int:appointment_id>/reschedule', methods=['GET', 'POST'])
@login_required
def reschedule(appointment_id):
    """Reschedule an existing appointment."""
    return render_template('patient/appointments.html', title='Reschedule Appointment', appointment_id=appointment_id)
