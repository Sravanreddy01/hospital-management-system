"""
Payment Model
Represents payment transactions in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Payment(db.Model):
    """Payment model for recording payment transactions"""
    
    __tablename__ = 'payments'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Payment details
    payment_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    payment_method = db.Column(db.String(50), nullable=False)  # cash, card, insurance, online
    transaction_id = db.Column(db.String(100), nullable=True, unique=True)
    notes = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='pending', nullable=False)  # pending, completed, failed, refunded
    
    # Timestamps
    payment_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    bill_id = db.Column(db.Integer, db.ForeignKey('bills.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', back_populates='payments')
    bill = db.relationship('Bill', back_populates='payments')
    
    def __init__(self, payment_number, amount, payment_method, patient_id, bill_id=None,
                 transaction_id=None, notes=None, status='pending'):
        self.payment_number = payment_number
        self.amount = amount
        self.payment_method = payment_method
        self.patient_id = patient_id
        self.bill_id = bill_id
        self.transaction_id = transaction_id
        self.notes = notes
        self.status = status
    
    def to_dict(self):
        """Convert payment object to dictionary"""
        return {
            'id': self.id,
            'payment_number': self.payment_number,
            'amount': float(self.amount),
            'payment_method': self.payment_method,
            'transaction_id': self.transaction_id,
            'notes': self.notes,
            'status': self.status,
            'payment_date': self.payment_date.isoformat(),
            'patient_id': self.patient_id,
            'bill_id': self.bill_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_completed(self):
        """Check if payment is completed"""
        return self.status == 'completed'
    
    def is_refunded(self):
        """Check if payment is refunded"""
        return self.status == 'refunded'
    
    def __repr__(self):
        return f'<Payment {self.payment_number}>'