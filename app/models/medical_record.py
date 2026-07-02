"""
Medical Record Model
Represents a patient's medical record in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class MedicalRecord(db.Model):
    """Medical record model for storing patient medical history"""
    
    __tablename__ = 'medical_records'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Medical record details
    record_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    diagnosis = db.Column(db.Text, nullable=True)
    symptoms = db.Column(db.Text, nullable=True)
    treatment = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    vitals = db.Column(db.Text, nullable=True)  # JSON string of vital signs
    allergies = db.Column(db.Text, nullable=True)  # JSON string of allergies
    chronic_conditions = db.Column(db.Text, nullable=True)  # JSON string of conditions
    current_medications = db.Column(db.Text, nullable=True)  # JSON string of medications
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', back_populates='medical_records')
    doctor = db.relationship('Doctor', back_populates='medical_records')
    appointment = db.relationship('Appointment', back_populates='medical_records')
    prescriptions = db.relationship('Prescription', back_populates='medical_record', cascade='all, delete-orphan')
    lab_reports = db.relationship('LabReport', back_populates='medical_record', cascade='all, delete-orphan')
    
    def __init__(self, record_number, patient_id, doctor_id, appointment_id=None, diagnosis=None,
                 symptoms=None, treatment=None, notes=None, vitals=None, allergies=None,
                 chronic_conditions=None, current_medications=None):
        self.record_number = record_number
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_id = appointment_id
        self.diagnosis = diagnosis
        self.symptoms = symptoms
        self.treatment = treatment
        self.notes = notes
        self.vitals = vitals
        self.allergies = allergies
        self.chronic_conditions = chronic_conditions
        self.current_medications = current_medications
    
    def to_dict(self):
        """Convert medical record object to dictionary"""
        return {
            'id': self.id,
            'record_number': self.record_number,
            'diagnosis': self.diagnosis,
            'symptoms': self.symptoms,
            'treatment': self.treatment,
            'notes': self.notes,
            'vitals': self.vitals,
            'allergies': self.allergies,
            'chronic_conditions': self.chronic_conditions,
            'current_medications': self.current_medications,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'appointment_id': self.appointment_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<MedicalRecord {self.record_number}>'