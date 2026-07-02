"""
Appointment Model
Represents an appointment in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Appointment(db.Model):
    """Appointment model for patient-doctor appointments"""
    
    __tablename__ = 'appointments'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Appointment details
    appointment_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    appointment_date = db.Column(db.Date, nullable=False, index=True)
    appointment_time = db.Column(db.Time, nullable=False)
    reason = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='scheduled', nullable=False)  # scheduled, confirmed, cancelled, completed
    priority = db.Column(db.String(20), default='normal', nullable=False)  # normal, urgent, emergency
    notes = db.Column(db.Text, nullable=True)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    
    # Relationships
    patient = db.relationship('Patient', back_populates='appointments')
    doctor = db.relationship('Doctor', back_populates='appointments')
    department = db.relationship('Department', back_populates='appointments')
    medical_records = db.relationship('MedicalRecord', back_populates='appointment', cascade='all, delete-orphan')
    
    def __init__(self, appointment_number, appointment_date, appointment_time, patient_id, doctor_id, 
                 department_id, reason=None, status='scheduled', priority='normal', notes=None):
        self.appointment_number = appointment_number
        self.appointment_date = appointment_date
        self.appointment_time = appointment_time
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.department_id = department_id
        self.reason = reason
        self.status = status
        self.priority = priority
        self.notes = notes
    
    def to_dict(self):
        """Convert appointment object to dictionary"""
        return {
            'id': self.id,
            'appointment_number': self.appointment_number,
            'appointment_date': self.appointment_date.isoformat(),
            'appointment_time': self.appointment_time.isoformat(),
            'reason': self.reason,
            'status': self.status,
            'priority': self.priority,
            'notes': self.notes,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'department_id': self.department_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Appointment {self.appointment_number}>'