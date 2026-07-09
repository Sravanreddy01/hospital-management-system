"""
app/services/patient_service.py - Patient Service

Business logic for patient CRUD, medical history retrieval,
and patient-specific data aggregation.

NOTE: Full implementation in Phase 3.
"""

from sqlalchemy import desc
from app.extensions import db
from app.models import Patient, Appointment, Bill, Notification

class PatientService:
    """
    Handles all patient-related business logic.

    Responsibilities:
    - Create / update / delete patient records
    - Retrieve patient profiles and aggregated health summaries
    - Manage patient-doctor relationships
    """

    @staticmethod
    def get_patient_by_user_id(user_id: int):
        """Retrieve Patient record for the given user ID."""
        return Patient.query.filter_by(user_id=user_id).first()

    @staticmethod
    def get_all_patients(page: int = 1, per_page: int = 10):
        """Paginated list of all patients (admin use)."""
        return Patient.query.order_by(desc(Patient.created_at)).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )

    @staticmethod
    def update_profile(patient_id: int, data: dict):
        """Update patient profile fields."""
        patient = Patient.query.get(patient_id)
        if not patient:
            return None

        allowed_fields = {
            'blood_type', 'emergency_contact_name', 'emergency_contact_phone',
            'emergency_contact_relation', 'insurance_provider',
            'insurance_policy_number', 'allergies', 'chronic_conditions',
            'current_medications'
        }
        for key, value in data.items():
            if key in allowed_fields:
                setattr(patient, key, value)
        db.session.commit()
        return patient

    @staticmethod
    def get_dashboard_summary(patient_id: int) -> dict:
        """
        Aggregate data for the patient dashboard:
        upcoming appointments, recent bills, unread notifications, etc.
        """
        upcoming = Appointment.query.filter(
            Appointment.patient_id == patient_id,
            Appointment.status.in_(('scheduled', 'confirmed'))
        ).order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc()).limit(5).all()

        recent_bills = Bill.query.filter_by(patient_id=patient_id).order_by(desc(Bill.created_at)).limit(5).all()

        patient = Patient.query.get(patient_id)
        unread_notifications = 0
        if patient and patient.user_id:
            unread_notifications = Notification.query.filter_by(
                user_id=patient.user_id,
                is_read=False
            ).count()

        return {
            'upcoming_appointments': [item.to_dict() for item in upcoming],
            'recent_bills': [item.to_dict() for item in recent_bills],
            'unread_notifications': unread_notifications
        }
