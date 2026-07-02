"""
app/services/patient_service.py - Patient Service

Business logic for patient CRUD, medical history retrieval,
and patient-specific data aggregation.

NOTE: Full implementation in Phase 3.
"""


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
        raise NotImplementedError("PatientService.get_patient_by_user_id – Phase 3")

    @staticmethod
    def get_all_patients(page: int = 1, per_page: int = 10):
        """Paginated list of all patients (admin use)."""
        raise NotImplementedError("PatientService.get_all_patients – Phase 3")

    @staticmethod
    def update_profile(patient_id: int, data: dict):
        """Update patient profile fields."""
        raise NotImplementedError("PatientService.update_profile – Phase 3")

    @staticmethod
    def get_dashboard_summary(patient_id: int) -> dict:
        """
        Aggregate data for the patient dashboard:
        upcoming appointments, recent bills, unread notifications, etc.
        """
        raise NotImplementedError("PatientService.get_dashboard_summary – Phase 3")
