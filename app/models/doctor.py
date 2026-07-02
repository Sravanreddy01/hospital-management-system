"""
Doctor Model
Represents a doctor in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Doctor(db.Model):
    """Doctor model for storing doctor-specific information"""
    
    __tablename__ = 'doctors'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Foreign key to users table
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=True)
    
    # Doctor-specific information
    employee_id = db.Column(db.String(50), unique=True, nullable=False, index=True)
    specialization = db.Column(db.String(100), nullable=False)
    license_number = db.Column(db.String(100), unique=True, nullable=False)
    education = db.Column(db.Text, nullable=True)  # JSON string of degrees
    experience_years = db.Column(db.Integer, nullable=True)
    biography = db.Column(db.Text, nullable=True)
    consultation_fee = db.Column(db.Numeric(10, 2), nullable=True)
    
    # Availability
    is_available = db.Column(db.Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=True)
    
    # Relationships
    user = db.relationship('User', backref=db.backref('doctor', uselist=False, cascade='all, delete-orphan'))
    department = db.relationship('Department', back_populates='doctors', foreign_keys=[department_id])
    appointments = db.relationship('Appointment', back_populates='doctor', cascade='all, delete-orphan')
    medical_records = db.relationship('MedicalRecord', back_populates='doctor', cascade='all, delete-orphan')
    prescriptions = db.relationship('Prescription', back_populates='doctor', cascade='all, delete-orphan')
    lab_requests = db.relationship('LabRequest', back_populates='doctor', cascade='all, delete-orphan')
    
    def __init__(self, user_id, employee_id=None, specialization=None, license_number=None, department_id=None,
                 education=None, experience_years=None, biography=None, consultation_fee=None,
                 first_name=None, last_name=None, experience=None):
        self.user_id = user_id
        self.employee_id = employee_id or f'DOC-{user_id or "NEW"}'
        self.specialization = specialization or 'General'
        self.license_number = license_number or f'LIC-{user_id or "NEW"}'
        self.department_id = department_id
        self.education = education
        self.experience_years = experience_years if experience_years is not None else experience
        self.biography = biography
        self.consultation_fee = consultation_fee
    
    def to_dict(self):
        """Convert doctor object to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'employee_id': self.employee_id,
            'specialization': self.specialization,
            'license_number': self.license_number,
            'department_id': self.department_id,
            'education': self.education,
            'experience_years': self.experience_years,
            'biography': self.biography,
            'consultation_fee': float(self.consultation_fee) if self.consultation_fee else None,
            'is_available': self.is_available,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Doctor {self.employee_id}>'
