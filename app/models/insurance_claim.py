"""
Insurance Claim Model
Represents an insurance claim in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class InsuranceClaim(db.Model):
    """Insurance claim model for processing insurance claims"""
    
    __tablename__ = 'insurance_claims'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Claim details
    claim_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    claimed_amount = db.Column(db.Numeric(10, 2), nullable=False)
    approved_amount = db.Column(db.Numeric(10, 2), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='submitted', nullable=False)  # submitted, approved, rejected, processed
    
    # Timestamps
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    approved_at = db.Column(db.DateTime, nullable=True)
    processed_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    insurance_id = db.Column(db.Integer, db.ForeignKey('insurances.id'), nullable=False)
    bill_id = db.Column(db.Integer, db.ForeignKey('bills.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', backref='insurance_claims')
    insurance = db.relationship('Insurance', back_populates='claims')
    bill = db.relationship('Bill', backref='insurance_claims')
    
    def __init__(self, claim_number, claimed_amount, patient_id, insurance_id, bill_id=None,
                 description=None, notes=None, status='submitted'):
        self.claim_number = claim_number
        self.claimed_amount = claimed_amount
        self.patient_id = patient_id
        self.insurance_id = insurance_id
        self.bill_id = bill_id
        self.description = description
        self.notes = notes
        self.status = status
    
    def to_dict(self):
        """Convert insurance claim object to dictionary"""
        return {
            'id': self.id,
            'claim_number': self.claim_number,
            'description': self.description,
            'claimed_amount': float(self.claimed_amount),
            'approved_amount': float(self.approved_amount) if self.approved_amount else None,
            'notes': self.notes,
            'status': self.status,
            'submitted_at': self.submitted_at.isoformat(),
            'approved_at': self.approved_at.isoformat() if self.approved_at else None,
            'processed_at': self.processed_at.isoformat() if self.processed_at else None,
            'patient_id': self.patient_id,
            'insurance_id': self.insurance_id,
            'bill_id': self.bill_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_approved(self):
        """Check if claim is approved"""
        return self.status == 'approved'
    
    def is_processed(self):
        """Check if claim is processed"""
        return self.status == 'processed'
    
    def mark_approved(self, approved_amount=None):
        """Mark claim as approved"""
        self.status = 'approved'
        self.approved_amount = approved_amount if approved_amount is not None else self.claimed_amount
        self.approved_at = datetime.utcnow()
    
    def mark_processed(self):
        """Mark claim as processed"""
        self.status = 'processed'
        self.processed_at = datetime.utcnow()
    
    def __repr__(self):
        return f'<InsuranceClaim {self.claim_number}>'