"""
Admission Model
Represents a patient admission in the hospital.
"""

from app.extensions import db
from datetime import datetime


class Admission(db.Model):
    """Admission model for patient admissions"""
    
    __tablename__ = 'admissions'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Admission details
    admission_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    admission_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    discharge_date = db.Column(db.DateTime, nullable=True)
    reason = db.Column(db.Text, nullable=True)
    diagnosis = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='admitted', nullable=False)  # admitted, discharged, transferred
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), nullable=True)
    bed_id = db.Column(db.Integer, db.ForeignKey('beds.id'), nullable=True)
    medical_record_id = db.Column(db.Integer, db.ForeignKey('medical_records.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', backref='admissions')
    doctor = db.relationship('Doctor', backref='admissions')
    room = db.relationship('Room', back_populates='admissions')
    bed = db.relationship('Bed', back_populates='admissions')
    medical_record = db.relationship('MedicalRecord', backref='admissions')
    bills = db.relationship('Bill', backref='admission', cascade='all, delete-orphan')
    
    def __init__(self, admission_number, patient_id, doctor_id, room_id=None, bed_id=None,
                 medical_record_id=None, reason=None, diagnosis=None, status='admitted'):
        self.admission_number = admission_number
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.room_id = room_id
        self.bed_id = bed_id
        self.medical_record_id = medical_record_id
        self.reason = reason
        self.diagnosis = diagnosis
        self.status = status
    
    def to_dict(self):
        """Convert admission object to dictionary"""
        return {
            'id': self.id,
            'admission_number': self.admission_number,
            'admission_date': self.admission_date.isoformat(),
            'discharge_date': self.discharge_date.isoformat() if self.discharge_date else None,
            'reason': self.reason,
            'diagnosis': self.diagnosis,
            'status': self.status,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'room_id': self.room_id,
            'bed_id': self.bed_id,
            'medical_record_id': self.medical_record_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_admitted(self):
        """Check if patient is currently admitted"""
        return self.status == 'admitted'
    
    def is_discharged(self):
        """Check if patient is discharged"""
        return self.status == 'discharged'
    
    def get_duration(self):
        """Get admission duration in days"""
        if self.discharge_date:
            duration = self.discharge_date - self.admission_date
        else:
            duration = datetime.utcnow() - self.admission_date
        return duration.days
    
    def __repr__(self):
        return f'<Admission {self.admission_number}>'