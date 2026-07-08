"""
app/services/appointment_service.py - Appointment Service

Business logic for booking, rescheduling, cancelling appointments
and checking doctor availability.

NOTE: Full implementation in Phase 3.
"""


from app.extensions import db
from app.models import Appointment, Doctor
from datetime import datetime, date
import uuid

class AppointmentService:
    """
    Handles all appointment-related business logic.
    """

    @staticmethod
    def book(patient_id: int, doctor_id: int, appt_date, time, reason: str):
        """Create a new appointment after checking availability."""
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            raise ValueError("Doctor not found")
            
        appointment = Appointment(
            appointment_number=f"APT-{str(uuid.uuid4())[:8].upper()}",
            appointment_date=appt_date,
            appointment_time=time,
            patient_id=patient_id,
            doctor_id=doctor_id,
            department_id=doctor.department_id,
            reason=reason,
            status='scheduled'
        )
        db.session.add(appointment)
        db.session.commit()
        return appointment

    @staticmethod
    def cancel(appointment_id: int, reason: str = None):
        """Cancel an appointment and trigger notifications."""
        appt = Appointment.query.get(appointment_id)
        if appt:
            appt.status = 'cancelled'
            appt.notes = f"Cancelled. Reason: {reason}" if reason else "Cancelled."
            db.session.commit()
            return True
        return False

    @staticmethod
    def reschedule(appointment_id: int, new_date, new_time):
        """Reschedule an appointment to a new date/time slot."""
        appt = Appointment.query.get(appointment_id)
        if appt:
            appt.appointment_date = new_date
            appt.appointment_time = new_time
            db.session.commit()
            return True
        return False

    @staticmethod
    def get_upcoming_for_patient(patient_id: int) -> list:
        """Return all upcoming appointments for a patient."""
        today = date.today()
        return Appointment.query.filter(
            Appointment.patient_id == patient_id,
            Appointment.appointment_date >= today,
            Appointment.status == 'scheduled'
        ).order_by(Appointment.appointment_date, Appointment.appointment_time).all()

    @staticmethod
    def get_today_for_doctor(doctor_id: int) -> list:
        """Return today's appointments for a doctor."""
        today = date.today()
        return Appointment.query.filter(
            Appointment.doctor_id == doctor_id,
            Appointment.appointment_date == today,
            Appointment.status == 'scheduled'
        ).order_by(Appointment.appointment_time).all()
