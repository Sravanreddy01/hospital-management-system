"""
app/services/doctor_service.py - Doctor Service

Business logic for doctor CRUD, availability management,
and doctor search/filter operations.

NOTE: Full implementation in Phase 3.
"""

from datetime import datetime
from sqlalchemy import desc
from app.extensions import db
from app.models import Doctor, Appointment, Prescription

class DoctorService:
    """
    Handles all doctor-related business logic.

    Responsibilities:
    - Create / update / delete doctor records
    - Manage schedule and availability slots
    - Search and filter doctors by department / specialization
    """

    @staticmethod
    def get_doctor_by_user_id(user_id: int):
        """Retrieve Doctor record linked to the given user ID."""
        return Doctor.query.filter_by(user_id=user_id).first()

    @staticmethod
    def get_all_doctors(page: int = 1, per_page: int = 10, department_id: int = None):
        """Paginated list of doctors, optionally filtered by department."""
        query = Doctor.query.order_by(desc(Doctor.created_at))
        if department_id:
            query = query.filter_by(department_id=department_id)
        return query.paginate(page=page, per_page=per_page, error_out=False)

    @staticmethod
    def update_profile(doctor_id: int, data: dict):
        """Update doctor profile fields."""
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return None

        allowed_fields = {
            'specialization', 'license_number', 'education', 'experience_years',
            'biography', 'consultation_fee', 'is_available', 'department_id'
        }
        for key, value in data.items():
            if key in allowed_fields:
                setattr(doctor, key, value)
        db.session.commit()
        return doctor

    @staticmethod
    def get_dashboard_summary(doctor_id: int) -> dict:
        """
        Aggregate data for the doctor dashboard:
        today's appointments, pending prescriptions, patient count, etc.
        """
        today = datetime.utcnow().date()
        todays_appointments = Appointment.query.filter_by(
            doctor_id=doctor_id,
            appointment_date=today
        ).order_by(Appointment.appointment_time.asc()).all()

        active_prescriptions = Prescription.query.filter_by(
            doctor_id=doctor_id,
            status='active'
        ).count()

        unique_patients = db.session.query(Appointment.patient_id).filter_by(
            doctor_id=doctor_id
        ).distinct().count()

        return {
            'todays_appointments': [item.to_dict() for item in todays_appointments],
            'active_prescriptions': active_prescriptions,
            'patient_count': unique_patients
        }

    @staticmethod
    def get_availability(doctor_id: int, date) -> list:
        """Return list of available time slots for a doctor on a given date."""
        doctor = Doctor.query.get(doctor_id)
        if not doctor or not doctor.is_available:
            return []

        booked = Appointment.query.filter_by(doctor_id=doctor_id, appointment_date=date).all()
        booked_slots = {item.appointment_time.strftime('%H:%M') for item in booked if item.status != 'cancelled'}
        default_slots = ['09:00', '10:00', '11:00', '12:00', '14:00', '15:00', '16:00', '17:00']
        return [slot for slot in default_slots if slot not in booked_slots]
