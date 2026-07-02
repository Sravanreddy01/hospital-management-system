"""
Department Model
Represents a department in the hospital.
"""

from app.extensions import db
from datetime import datetime


class Department(db.Model):
    """Department model for hospital departments"""
    
    __tablename__ = 'departments'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Department details
    name = db.Column(db.String(100), unique=True, nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    head_doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=True)
    location = db.Column(db.String(100), nullable=True)
    contact_number = db.Column(db.String(20), nullable=True)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    doctors = db.relationship(
        'Doctor',
        back_populates='department',
        cascade='all, delete-orphan',
        foreign_keys='Doctor.department_id',
    )
    head_doctor = db.relationship('Doctor', foreign_keys=[head_doctor_id], backref='headed_department')
    appointments = db.relationship('Appointment', back_populates='department', cascade='all, delete-orphan')
    
    def __init__(self, name, description=None, head_doctor_id=None, location=None, contact_number=None):
        self.name = name
        self.description = description
        self.head_doctor_id = head_doctor_id
        self.location = location
        self.contact_number = contact_number
    
    def to_dict(self):
        """Convert department object to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'head_doctor_id': self.head_doctor_id,
            'location': self.location,
            'contact_number': self.contact_number,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Department {self.name}>'
