"""
Insurance Model
Represents patient insurance information in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Insurance(db.Model):
    """Insurance model for patient insurance policies"""
    
    __tablename__ = 'insurances'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Insurance details
    policy_number = db.Column(db.String(100), unique=True, nullable=False, index=True)
    provider = db.Column(db.String(100), nullable=False)
    plan_name = db.Column(db.String(100), nullable=False)
    group_number = db.Column(db.String(50), nullable=True)
    effective_date = db.Column(db.Date, nullable=False)
    expiration_date = db.Column(db.Date, nullable=True)
    copay_amount = db.Column(db.Numeric(10, 2), nullable=True)
    deductible_amount = db.Column(db.Numeric(10, 2), nullable=True)
    coverage_percentage = db.Column(db.Integer, nullable=True)  # 0-100
    
    # Status
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    
    # Relationships
    patient = db.relationship('Patient', backref='insurances')
    claims = db.relationship('InsuranceClaim', back_populates='insurance', cascade='all, delete-orphan')
    
    def __init__(self, policy_number, provider, plan_name, patient_id, effective_date,
                 group_number=None, expiration_date=None, copay_amount=None, 
                 deductible_amount=None, coverage_percentage=None):
        self.policy_number = policy_number
        self.provider = provider
        self.plan_name = plan_name
        self.patient_id = patient_id
        self.effective_date = effective_date
        self.group_number = group_number
        self.expiration_date = expiration_date
        self.copay_amount = copay_amount
        self.deductible_amount = deductible_amount
        self.coverage_percentage = coverage_percentage
    
    def to_dict(self):
        """Convert insurance object to dictionary"""
        return {
            'id': self.id,
            'policy_number': self.policy_number,
            'provider': self.provider,
            'plan_name': self.plan_name,
            'group_number': self.group_number,
            'effective_date': self.effective_date.isoformat(),
            'expiration_date': self.expiration_date.isoformat() if self.expiration_date else None,
            'copay_amount': float(self.copay_amount) if self.copay_amount else None,
            'deductible_amount': float(self.deductible_amount) if self.deductible_amount else None,
            'coverage_percentage': self.coverage_percentage,
            'is_active': self.is_active,
            'patient_id': self.patient_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_valid(self):
        """Check if insurance policy is currently valid"""
        from datetime import date
        today = date.today()
        if self.expiration_date:
            return self.is_active and self.effective_date <= today <= self.expiration_date
        return self.is_active and self.effective_date <= today
    
    def __repr__(self):
        return f'<Insurance {self.policy_number}>'