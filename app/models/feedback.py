"""
Feedback Model
Represents patient feedback in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Feedback(db.Model):
    """Feedback model for collecting patient feedback"""
    
    __tablename__ = 'feedback'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Feedback details
    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    rating = db.Column(db.Integer, nullable=True)  # 1-5 stars
    category = db.Column(db.String(50), nullable=True)  # service, doctor, facility, billing, etc.
    status = db.Column(db.String(20), default='submitted', nullable=False)  # submitted, reviewed, resolved, closed
    
    # Timestamps
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    resolved_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=True)
    
    # Relationships
    patient = db.relationship('Patient', backref='feedbacks')
    doctor = db.relationship('Doctor', backref='feedbacks')
    user = db.relationship('User', back_populates='feedbacks')
    
    def __init__(self, subject, message, patient_id, doctor_id=None, rating=None, 
                 category=None, status='submitted'):
        self.subject = subject
        self.message = message
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.rating = rating
        self.category = category
        self.status = status
    
    def to_dict(self):
        """Convert feedback object to dictionary"""
        return {
            'id': self.id,
            'subject': self.subject,
            'message': self.message,
            'rating': self.rating,
            'category': self.category,
            'status': self.status,
            'submitted_at': self.submitted_at.isoformat(),
            'resolved_at': self.resolved_at.isoformat() if self.resolved_at else None,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_resolved(self):
        """Check if feedback is resolved"""
        return self.status == 'resolved'
    
    def mark_as_resolved(self):
        """Mark feedback as resolved"""
        self.status = 'resolved'
        self.resolved_at = datetime.utcnow()
    
    def __repr__(self):
        return f'<Feedback {self.subject}>'