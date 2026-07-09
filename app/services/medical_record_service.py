"""
app/services/medical_record_service.py - Medical Record Service

NOTE: Full implementation in Phase 3.
"""

from datetime import datetime
from app.extensions import db
from app.models import MedicalRecord


class MedicalRecordService:
    @staticmethod
    def create(patient_id: int, doctor_id: int, data: dict):
        """Create a new medical record entry."""
        record_number = data.get('record_number') or f"MR-{patient_id}-{int(datetime.utcnow().timestamp())}"
        record = MedicalRecord(
            record_number=record_number,
            patient_id=patient_id,
            doctor_id=doctor_id,
            appointment_id=data.get('appointment_id'),
            diagnosis=data.get('diagnosis'),
            symptoms=data.get('symptoms'),
            treatment=data.get('treatment'),
            notes=data.get('notes'),
            vitals=data.get('vitals'),
            allergies=data.get('allergies'),
            chronic_conditions=data.get('chronic_conditions'),
            current_medications=data.get('current_medications')
        )
        db.session.add(record)
        db.session.commit()
        return record

    @staticmethod
    def get_for_patient(patient_id: int) -> list:
        """Retrieve all medical records for a patient."""
        return MedicalRecord.query.filter_by(patient_id=patient_id).order_by(MedicalRecord.created_at.desc()).all()

    @staticmethod
    def get_detail(record_id: int):
        """Retrieve a single medical record by ID."""
        return MedicalRecord.query.get(record_id)
