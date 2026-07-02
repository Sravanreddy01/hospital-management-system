"""
app/services/doctor_service.py - Doctor Service

Business logic for doctor CRUD, availability management,
and doctor search/filter operations.

NOTE: Full implementation in Phase 3.
"""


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
        raise NotImplementedError("DoctorService.get_doctor_by_user_id – Phase 3")

    @staticmethod
    def get_all_doctors(page: int = 1, per_page: int = 10, department_id: int = None):
        """Paginated list of doctors, optionally filtered by department."""
        raise NotImplementedError("DoctorService.get_all_doctors – Phase 3")

    @staticmethod
    def update_profile(doctor_id: int, data: dict):
        """Update doctor profile fields."""
        raise NotImplementedError("DoctorService.update_profile – Phase 3")

    @staticmethod
    def get_dashboard_summary(doctor_id: int) -> dict:
        """
        Aggregate data for the doctor dashboard:
        today's appointments, pending prescriptions, patient count, etc.
        """
        raise NotImplementedError("DoctorService.get_dashboard_summary – Phase 3")

    @staticmethod
    def get_availability(doctor_id: int, date) -> list:
        """Return list of available time slots for a doctor on a given date."""
        raise NotImplementedError("DoctorService.get_availability – Phase 3")
