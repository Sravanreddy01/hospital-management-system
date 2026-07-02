"""
app/services/medical_record_service.py - Medical Record Service

NOTE: Full implementation in Phase 3.
"""


class MedicalRecordService:
    @staticmethod
    def create(patient_id: int, doctor_id: int, data: dict):
        """Create a new medical record entry."""
        raise NotImplementedError("MedicalRecordService.create – Phase 3")

    @staticmethod
    def get_for_patient(patient_id: int) -> list:
        """Retrieve all medical records for a patient."""
        raise NotImplementedError("MedicalRecordService.get_for_patient – Phase 3")

    @staticmethod
    def get_detail(record_id: int):
        """Retrieve a single medical record by ID."""
        raise NotImplementedError("MedicalRecordService.get_detail – Phase 3")
