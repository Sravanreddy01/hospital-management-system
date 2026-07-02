"""
Lab Request Model
Represents a laboratory test request in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class LabRequest(db.Model):
    """Lab request model for requesting laboratory tests"""
    
    __tablename__ = 'lab_requests'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Request details
    request_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    notes = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='requested', nullable=False)  # requested, collected, processing, completed
    
    # Timestamps
    requested_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    sample_collected_at = db.Column(db.DateTime, nullable=True)
    processed_at = db.Column(db.DateTime, nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    lab_test_id = db.Column(db.Integer, db.ForeignKey('lab_tests.id'), nullable=False)
    medical_record_id = db.Column(db.Integer, db.ForeignKey('medical_records.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', backref='lab_requests')
    doctor = db.relationship('Doctor', back_populates='lab_requests')
    lab_test = db.relationship('LabTest', back_populates='lab_requests')
    medical_record = db.relationship('MedicalRecord', backref='lab_requests')
    lab_reports = db.relationship('LabReport', backref='lab_request', cascade='all, delete-orphan')
    
    def __init__(self, request_number, patient_id, doctor_id, lab_test_id, medical_record_id=None,
                 notes=None, status='requested'):
        self.request_number = request_number
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.lab_test_id = lab_test_id
        self.medical_record_id = medical_record_id
        self.notes = notes
        self.status = status
    
    def to_dict(self):
        """Convert lab request object to dictionary"""
        return {
            'id': self.id,
            'request_number': self.request_number,
            'notes': self.notes,
            'status': self.status,
            'requested_at': self.requested_at.isoformat(),
            'sample_collected_at': self.sample_collected_at.isoformat() if self.sample_collected_at else None,
            'processed_at': self.processed_at.isoformat() if self.processed_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'lab_test_id': self.lab_test_id,
            'medical_record_id': self.medical_record_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_completed(self):
        """Check if lab request is completed"""
        return self.status == 'completed'
    
    def mark_sample_collected(self):
        """Mark sample as collected"""
        self.status = 'collected'
        self.sample_collected_at = datetime.utcnow()
    
    def mark_processing(self):
        """Mark request as processing"""
        self.status = 'processing'
        self.processed_at = datetime.utcnow()
    
    def mark_completed(self):
        """Mark request as completed"""
        self.status = 'completed'
        self.completed_at = datetime.utcnow()
    
    def __repr__(self):
        return f'<LabRequest {self.request_number}>'