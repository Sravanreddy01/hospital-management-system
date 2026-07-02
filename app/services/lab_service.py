"""
app/services/lab_service.py - Laboratory Service

NOTE: Full implementation in Phase 3.
"""


class LabService:
    @staticmethod
    def create_request(patient_id: int, doctor_id: int, tests: list):
        """Submit a new lab test request."""
        raise NotImplementedError("LabService.create_request – Phase 3")

    @staticmethod
    def upload_report(request_id: int, report_data: dict):
        """Upload a completed lab report."""
        raise NotImplementedError("LabService.upload_report – Phase 3")

    @staticmethod
    def get_reports_for_patient(patient_id: int) -> list:
        """Retrieve all lab reports for a patient."""
        raise NotImplementedError("LabService.get_reports_for_patient – Phase 3")
