"""
Billing Model
Represents billing and payment information in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Bill(db.Model):
    """Bill model for patient billing"""
    
    __tablename__ = 'bills'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Bill details
    bill_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    total_amount = db.Column(db.Numeric(10, 2), nullable=False)
    discount_amount = db.Column(db.Numeric(10, 2), default=0.00, nullable=False)
    tax_amount = db.Column(db.Numeric(10, 2), default=0.00, nullable=False)
    net_amount = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), default='pending', nullable=False)  # pending, paid, partially_paid, cancelled
    
    # Timestamps
    billed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    due_at = db.Column(db.DateTime, nullable=True)
    paid_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.id'), nullable=True)
    medical_record_id = db.Column(db.Integer, db.ForeignKey('medical_records.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', back_populates='bills')
    appointment = db.relationship('Appointment', backref='bills')
    medical_record = db.relationship('MedicalRecord', backref='bills')
    payments = db.relationship('Payment', back_populates='bill', cascade='all, delete-orphan')
    
    def __init__(self, bill_number, total_amount, patient_id, net_amount=None, appointment_id=None,
                 medical_record_id=None, description=None, discount_amount=0.00, tax_amount=0.00, 
                 status='pending', due_at=None):
        self.bill_number = bill_number
        self.total_amount = total_amount
        self.patient_id = patient_id
        self.appointment_id = appointment_id
        self.medical_record_id = medical_record_id
        self.description = description
        self.discount_amount = discount_amount
        self.tax_amount = tax_amount
        self.net_amount = net_amount if net_amount is not None else total_amount
        self.status = status
        self.due_at = due_at
    
    def to_dict(self):
        """Convert bill object to dictionary"""
        return {
            'id': self.id,
            'bill_number': self.bill_number,
            'description': self.description,
            'total_amount': float(self.total_amount),
            'discount_amount': float(self.discount_amount),
            'tax_amount': float(self.tax_amount),
            'net_amount': float(self.net_amount),
            'status': self.status,
            'billed_at': self.billed_at.isoformat(),
            'due_at': self.due_at.isoformat() if self.due_at else None,
            'paid_at': self.paid_at.isoformat() if self.paid_at else None,
            'patient_id': self.patient_id,
            'appointment_id': self.appointment_id,
            'medical_record_id': self.medical_record_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_paid(self):
        """Check if bill is fully paid"""
        return self.status == 'paid'
    
    def is_overdue(self):
        """Check if bill is overdue"""
        if self.due_at and self.status != 'paid':
            from datetime import datetime
            return self.due_at < datetime.utcnow()
        return False
    
    def get_balance_due(self):
        """Calculate remaining balance due"""
        total_paid = sum(payment.amount for payment in self.payments if payment.status == 'completed')
        return float(self.net_amount) - total_paid
    
    def __repr__(self):
        return f'<Bill {self.bill_number}>'