"""
app/services/lab_service.py - Laboratory Service

NOTE: Full implementation in Phase 3.
"""

from datetime import datetime
from app.extensions import db
from app.models import LabRequest, LabReport


class LabService:
    @staticmethod
    def create_request(patient_id: int, doctor_id: int, tests: list):
        """Submit a new lab test request."""
        requests = []
        for test in tests:
            request = LabRequest(
                request_number=f"LABREQ-{patient_id}-{test.get('lab_test_id')}-{int(datetime.utcnow().timestamp())}",
                patient_id=patient_id,
                doctor_id=doctor_id,
                lab_test_id=test.get('lab_test_id'),
                medical_record_id=test.get('medical_record_id'),
                notes=test.get('notes'),
                status='requested'
            )
            db.session.add(request)
            requests.append(request)
        db.session.commit()
        return requests

    @staticmethod
    def upload_report(request_id: int, report_data: dict):
        """Upload a completed lab report."""
        request = LabRequest.query.get(request_id)
        if not request:
            raise ValueError('Lab request not found')

        report = LabReport(
            report_number=report_data.get('report_number') or f"LABREP-{request.id}-{int(datetime.utcnow().timestamp())}",
            patient_id=request.patient_id,
            doctor_id=request.doctor_id,
            lab_test_id=request.lab_test_id,
            medical_record_id=request.medical_record_id,
            test_result=report_data.get('test_result'),
            remarks=report_data.get('remarks'),
            status='completed'
        )
        report.completed_at = datetime.utcnow()
        request.mark_completed()
        db.session.add(report)
        db.session.commit()
        return report

    @staticmethod
    def get_reports_for_patient(patient_id: int) -> list:
        """Retrieve all lab reports for a patient."""
        return LabReport.query.filter_by(patient_id=patient_id).order_by(LabReport.created_at.desc()).all()
