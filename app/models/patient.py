"""
Patient Model
Represents a patient in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Patient(db.Model):
    """Patient model for storing patient-specific information"""
    
    __tablename__ = 'patients'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Foreign key to users table
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=True)
    
    # Patient-specific information
    medical_record_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    blood_type = db.Column(db.String(10), nullable=True)
    emergency_contact_name = db.Column(db.String(100), nullable=True)
    emergency_contact_phone = db.Column(db.String(20), nullable=True)
    emergency_contact_relation = db.Column(db.String(50), nullable=True)
    insurance_provider = db.Column(db.String(100), nullable=True)
    insurance_policy_number = db.Column(db.String(100), nullable=True)
    allergies = db.Column(db.Text, nullable=True)  # JSON string of allergies
    chronic_conditions = db.Column(db.Text, nullable=True)  # JSON string of conditions
    current_medications = db.Column(db.Text, nullable=True)  # JSON string of medications
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    user = db.relationship('User', backref=db.backref('patient', uselist=False, cascade='all, delete-orphan'))
    appointments = db.relationship('Appointment', back_populates='patient', cascade='all, delete-orphan')
    medical_records = db.relationship('MedicalRecord', back_populates='patient', cascade='all, delete-orphan')
    prescriptions = db.relationship('Prescription', back_populates='patient', cascade='all, delete-orphan')
    lab_reports = db.relationship('LabReport', back_populates='patient', cascade='all, delete-orphan')
    bills = db.relationship('Bill', back_populates='patient', cascade='all, delete-orphan')
    payments = db.relationship('Payment', back_populates='patient', cascade='all, delete-orphan')
    
    def __init__(self, user_id, medical_record_number=None, blood_type=None, emergency_contact_name=None,
                 emergency_contact_phone=None, emergency_contact_relation=None, insurance_provider=None,
                 insurance_policy_number=None, allergies=None, chronic_conditions=None, current_medications=None,
                 first_name=None, last_name=None, date_of_birth=None, gender=None, phone=None, blood_group=None):
        self.user_id = user_id
        self.medical_record_number = medical_record_number or f'MRN-{user_id or "NEW"}'
        self.blood_type = blood_type or blood_group
        self.emergency_contact_name = emergency_contact_name
        self.emergency_contact_phone = emergency_contact_phone
        self.emergency_contact_relation = emergency_contact_relation
        self.insurance_provider = insurance_provider
        self.insurance_policy_number = insurance_policy_number
        self.allergies = allergies
        self.chronic_conditions = chronic_conditions
        self.current_medications = current_medications
    
    def to_dict(self):
        """Convert patient object to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'medical_record_number': self.medical_record_number,
            'blood_type': self.blood_type,
            'emergency_contact_name': self.emergency_contact_name,
            'emergency_contact_phone': self.emergency_contact_phone,
            'emergency_contact_relation': self.emergency_contact_relation,
            'insurance_provider': self.insurance_provider,
            'insurance_policy_number': self.insurance_policy_number,
            'allergies': self.allergies,
            'chronic_conditions': self.chronic_conditions,
            'current_medications': self.current_medications,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Patient {self.medical_record_number}>'
