"""
Prescription Model
Represents a prescription in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Prescription(db.Model):
    """Prescription model for storing doctor prescriptions"""
    
    __tablename__ = 'prescriptions'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Prescription details
    prescription_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    dosage = db.Column(db.String(100), nullable=False)
    frequency = db.Column(db.String(50), nullable=False)  # e.g., "twice daily", "once daily"
    duration = db.Column(db.String(50), nullable=False)  # e.g., "7 days", "2 weeks"
    instructions = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='active', nullable=False)  # active, dispensed, expired, cancelled
    
    # Timestamps
    prescribed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=True)
    dispensed_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    medical_record_id = db.Column(db.Integer, db.ForeignKey('medical_records.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', back_populates='prescriptions')
    doctor = db.relationship('Doctor', back_populates='prescriptions')
    medical_record = db.relationship('MedicalRecord', back_populates='prescriptions')
    
    def __init__(self, prescription_number, dosage, frequency, duration, patient_id, doctor_id,
                 medical_record_id=None, instructions=None, status='active', expires_at=None):
        self.prescription_number = prescription_number
        self.dosage = dosage
        self.frequency = frequency
        self.duration = duration
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.medical_record_id = medical_record_id
        self.instructions = instructions
        self.status = status
        self.expires_at = expires_at
    
    def to_dict(self):
        """Convert prescription object to dictionary"""
        return {
            'id': self.id,
            'prescription_number': self.prescription_number,
            'dosage': self.dosage,
            'frequency': self.frequency,
            'duration': self.duration,
            'instructions': self.instructions,
            'status': self.status,
            'prescribed_at': self.prescribed_at.isoformat(),
            'expires_at': self.expires_at.isoformat() if self.expires_at else None,
            'dispensed_at': self.dispensed_at.isoformat() if self.dispensed_at else None,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'medical_record_id': self.medical_record_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Prescription {self.prescription_number}>'