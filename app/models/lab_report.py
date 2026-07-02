"""
Lab Report Model
Represents a laboratory report in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class LabReport(db.Model):
    """Lab report model for storing laboratory test results"""
    
    __tablename__ = 'lab_reports'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Report details
    report_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    test_result = db.Column(db.Text, nullable=True)  # JSON string of test results
    remarks = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='pending', nullable=False)  # pending, completed, reviewed
    
    # Timestamps
    requested_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    completed_at = db.Column(db.DateTime, nullable=True)
    reviewed_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    lab_test_id = db.Column(db.Integer, db.ForeignKey('lab_tests.id'), nullable=False)
    medical_record_id = db.Column(db.Integer, db.ForeignKey('medical_records.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', back_populates='lab_reports')
    doctor = db.relationship('Doctor', backref='lab_reports')
    lab_test = db.relationship('LabTest', back_populates='lab_reports')
    medical_record = db.relationship('MedicalRecord', back_populates='lab_reports')
    
    def __init__(self, report_number, patient_id, doctor_id, lab_test_id, medical_record_id=None,
                 test_result=None, remarks=None, status='pending'):
        self.report_number = report_number
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.lab_test_id = lab_test_id
        self.medical_record_id = medical_record_id
        self.test_result = test_result
        self.remarks = remarks
        self.status = status
    
    def to_dict(self):
        """Convert lab report object to dictionary"""
        return {
            'id': self.id,
            'report_number': self.report_number,
            'test_result': self.test_result,
            'remarks': self.remarks,
            'status': self.status,
            'requested_at': self.requested_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'reviewed_at': self.reviewed_at.isoformat() if self.reviewed_at else None,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'lab_test_id': self.lab_test_id,
            'medical_record_id': self.medical_record_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_completed(self):
        """Check if lab report is completed"""
        return self.status == 'completed'
    
    def is_reviewed(self):
        """Check if lab report is reviewed"""
        return self.status == 'reviewed'
    
    def __repr__(self):
        return f'<LabReport {self.report_number}>'