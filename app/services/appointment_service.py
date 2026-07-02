"""
app/services/appointment_service.py - Appointment Service

Business logic for booking, rescheduling, cancelling appointments
and checking doctor availability.

NOTE: Full implementation in Phase 3.
"""


class AppointmentService:
    """
    Handles all appointment-related business logic.

    Responsibilities:
    - Book new appointments with conflict detection
    - Reschedule and cancel existing appointments
    - Send automated reminders
    - Provide calendar data for doctors and patients
    """

    @staticmethod
    def book(patient_id: int, doctor_id: int, date, time, reason: str):
        """Create a new appointment after checking availability."""
        raise NotImplementedError("AppointmentService.book – Phase 3")

    @staticmethod
    def cancel(appointment_id: int, reason: str = None):
        """Cancel an appointment and trigger notifications."""
        raise NotImplementedError("AppointmentService.cancel – Phase 3")

    @staticmethod
    def reschedule(appointment_id: int, new_date, new_time):
        """Reschedule an appointment to a new date/time slot."""
        raise NotImplementedError("AppointmentService.reschedule – Phase 3")

    @staticmethod
    def get_upcoming_for_patient(patient_id: int) -> list:
        """Return all upcoming appointments for a patient."""
        raise NotImplementedError("AppointmentService.get_upcoming_for_patient – Phase 3")

    @staticmethod
    def get_today_for_doctor(doctor_id: int) -> list:
        """Return today's appointments for a doctor."""
        raise NotImplementedError("AppointmentService.get_today_for_doctor – Phase 3")
