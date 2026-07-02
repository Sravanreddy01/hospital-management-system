"""
Bed Model
Represents a bed in a hospital room.
"""

from app.extensions import db
from datetime import datetime


class Bed(db.Model):
    """Bed model for hospital beds"""
    
    __tablename__ = 'beds'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Bed details
    bed_number = db.Column(db.String(20), nullable=False, index=True)
    bed_type = db.Column(db.String(50), nullable=False)  # general, private, icu, etc.
    description = db.Column(db.Text, nullable=True)
    
    # Status
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    status = db.Column(db.String(20), default='available', nullable=False)  # available, occupied, maintenance, reserved
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), nullable=False)
    
    # Relationships
    room = db.relationship('Room', back_populates='beds')
    admissions = db.relationship('Admission', back_populates='bed', cascade='all, delete-orphan')
    
    def __init__(self, bed_number, bed_type, room_id, description=None):
        self.bed_number = bed_number
        self.bed_type = bed_type
        self.room_id = room_id
        self.description = description
    
    def to_dict(self):
        """Convert bed object to dictionary"""
        return {
            'id': self.id,
            'bed_number': self.bed_number,
            'bed_type': self.bed_type,
            'description': self.description,
            'is_active': self.is_active,
            'status': self.status,
            'room_id': self.room_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_available(self):
        """Check if bed is available"""
        return self.status == 'available'
    
    def __repr__(self):
        return f'<Bed {self.bed_number}>'