"""
Lab Test Model
Represents a laboratory test in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class LabTest(db.Model):
    """Lab test model for laboratory test types"""
    
    __tablename__ = 'lab_tests'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Test details
    name = db.Column(db.String(100), nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    category = db.Column(db.String(50), nullable=True)  # Hematology, Biochemistry, Microbiology, etc.
    normal_range = db.Column(db.String(100), nullable=True)  # e.g., "70-100 mg/dL"
    unit = db.Column(db.String(20), nullable=True)  # mg/dL, mmol/L, etc.
    price = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Turnaround time
    turnaround_time_hours = db.Column(db.Integer, nullable=True)  # Expected hours to complete test
    
    # Status
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    lab_reports = db.relationship('LabReport', back_populates='lab_test', cascade='all, delete-orphan')
    lab_requests = db.relationship('LabRequest', back_populates='lab_test', cascade='all, delete-orphan')
    
    def __init__(self, name, price, description=None, category=None, normal_range=None, 
                 unit=None, turnaround_time_hours=None):
        self.name = name
        self.price = price
        self.description = description
        self.category = category
        self.normal_range = normal_range
        self.unit = unit
        self.turnaround_time_hours = turnaround_time_hours
    
    def to_dict(self):
        """Convert lab test object to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'category': self.category,
            'normal_range': self.normal_range,
            'unit': self.unit,
            'price': float(self.price),
            'turnaround_time_hours': self.turnaround_time_hours,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<LabTest {self.name}>'